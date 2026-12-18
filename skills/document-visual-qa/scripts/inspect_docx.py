#!/usr/bin/env python3
"""Read-only DOCX section and paragraph/style inventory, not layout proof."""
import argparse,json,zipfile,xml.etree.ElementTree as ET,collections
N='http://schemas.openxmlformats.org/wordprocessingml/2006/main';ns={'w':N};q=lambda x:'{'+N+'}'+x

def inspect(path):
    with zipfile.ZipFile(path) as z:
        def read(n):
            if z.getinfo(n).file_size>20_000_000:raise ValueError('XML too large')
            return ET.fromstring(z.read(n))
        root=read('word/document.xml');sections=[];styles=collections.Counter()
        for sec in root.findall('.//w:sectPr',ns):
            record={}
            for tag in ('pgSz','pgMar','pgNumType','cols','type'):
                x=sec.find('w:'+tag,ns)
                if x is not None:record[tag]={k.split('}')[-1]:v for k,v in x.attrib.items()}
            sections.append(record)
        for p in root.findall('.//w:p',ns):
            st=p.find('w:pPr/w:pStyle',ns);styles[st.get(q('val')) if st is not None else '(default)']+=1
        return {'sections':sections,'paragraph_styles':dict(styles),'tables':len(root.findall('.//w:tbl',ns)),'field_codes':len(root.findall('.//w:instrText',ns))+len(root.findall('.//w:fldSimple',ns)),'limitations':'Explicit XML only; style inheritance, rendered pagination, field values and overflow need editor/render verification.'}
def check_contents(pages, toc_pages):
    """Exact candidates only. Never infer printed numbers from PDF position."""
    import re
    titles = collections.defaultdict(list)
    entries, uncertain, missing_text = [], 0, 0
    for page, text in enumerate(pages, 1):
        lines = [' '.join(x.casefold().split()) for x in text.splitlines() if x.strip()]
        if not lines:
            missing_text += 1
            continue
        if page in toc_pages:
            for line in lines:
                match = re.fullmatch(r'(.+?)\s*(?:\.\s*){2,}([0-9]{1,5})', line)
                if match:
                    entries.append((page, match[1].strip(), int(match[2])))
                elif line not in ('оглавление','содержание') and not line.isdecimal():
                    uncertain += 1
            continue
        numbers = {int(x) for x in (lines[0], lines[-1]) if re.fullmatch('[0-9]{1,5}',x)}
        for title in set(lines):
            titles[title].append((page, next(iter(numbers)) if len(numbers)==1 else None))
    issues, checked = [], 0
    for index,(source,title,expected) in enumerate(entries,1):
        matches = titles.get(title,[])
        actual = matches[0][1] if len(matches)==1 else None
        checked += actual is not None
        if actual != expected:
            issues.append(dict(entry=index, toc_page=source, expected=expected, printed=actual,
                               pdf_page=matches[0][0] if len(matches)==1 else None))
    return dict(status='REVIEW' if checked and issues and any(x['printed'] is not None for x in issues)
                else 'INCONCLUSIVE' if not checked or uncertain or missing_text or issues else 'MATCHED_CANDIDATES',
                entries=len(entries), checked=checked, unparsed_lines=uncertain, pages_without_text=missing_text,
                issues=issues, limitations='Text candidates only. Null means ambiguous. Inspect actual rendered pages.')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('file')
    p.add_argument('--pdf')
    p.add_argument('--toc-pages',type=int,nargs='+')
    a=p.parse_args()
    if bool(a.pdf)!=bool(a.toc_pages):
        p.error('Supply --pdf and --toc-pages together')
    result=inspect(a.file)
    if a.pdf:
        try:
            from pypdf import PdfReader
            pdf=PdfReader(a.pdf)
            if min(a.toc_pages)<1 or max(a.toc_pages)>len(pdf.pages):
                p.error('TOC page outside PDF')
            result['toc']=check_contents((page.extract_text() or '' for page in pdf.pages),set(a.toc_pages))
        except ImportError:
            p.error('Optional PDF check requires pypdf')
        except Exception as exc:
            p.error('Cannot verify PDF: '+type(exc).__name__)
    print(json.dumps(result,indent=2))
