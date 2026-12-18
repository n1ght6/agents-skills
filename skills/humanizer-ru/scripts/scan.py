#!/usr/bin/env python3
"""Read-only Russian prose hints and partial before/after comparison; stdlib only.

Findings are candidates for contextual review, never authorship or quality scores.
"""
from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import statistics
import sys

PATTERNS = {
    'empty-introduction': r'\b(?:в современном мире|в современную эпоху|в сегодняшнем мире)\b',
    'preface': r'\b(?:важно отметить|стоит отметить|следует подчеркнуть|необходимо отметить)\b',
    'formulaic-end': r'\b(?:таким образом,? можно сделать вывод|подводя итоги,? следует отметить)\b',
    'inflated-vocab': r'\b(?:открывает новые горизонты|выводит на новый уровень|играет ключевую роль|широкий спектр возможностей)\b',
    'chatbot-wrapper': r'\b(?:отличный вопрос|надеюсь,? это поможет|вот (?:улучшенная|исправленная|обновлённая) версия)\b',
    'bureaucratic-verb': r'\b(?:осуществля(?:ется|ют|ет|ть)|производи(?:тся|ть|м))\s+(?:проведени[ея]|проверки|обработки|реализаци[июе])\b',
    'unnecessary-today': r'\bна сегодняшний день\b',
    'empty-generalisation': r'\b(?:невозможно переоценить|комплексный подход к решению|неотъемлемой частью современного)\b',
    'over-framing': r'\b(?:давайте погрузимся|давайте рассмотрим подробнее|в данной статье мы рассмотрим)\b',
    'calque': r'\b(?:адресовать проблему|доставлять ценность|на другой руке|сделать решение)\b',
}
GENRE_SKIP = {
    'general': set(),
    'social': set(),
    'marketing': set(),
    'technical': {'preface'},
    'academic': {'preface', 'formulaic-end'},
    'legal': set(PATTERNS) - {'chatbot-wrapper'},
    'fiction': set(PATTERNS) - {'chatbot-wrapper'},
    'news': {'preface', 'formulaic-end', 'bureaucratic-verb', 'unnecessary-today'},
}
NOTICE = ('Heuristic style hints, not evidence of AI authorship; '
          'zero hits does not mean good prose. No quality score is computed.')
_FENCE = re.compile(r'^ {0,3}(`{3,}|~{3,})(.*)$')
_CLOSE = re.compile(r'^ {0,3}(`{3,}|~{3,})\s*$')
_BLOCK = re.compile(r'^ {0,3}(?:#{1,6}\s|[-*+]\s|\d+[.)]\s|`{3,}|~{3,})')
URL = re.compile(r'https?://[^\s<>\]»"()]+|\b[\w.-]+@[\w.-]+\.[A-Za-z]{2,}\b', re.I)
NUMBER = re.compile(r'(?<![\w])[-+−]?(?:\d{1,3}(?:[ \u00a0\u202f]\d{3})+|\d+)(?:[.,:/-]\d+)*(?!\w)')
UNIT = re.compile(r'\s*(%|п\.?\s*п\.?|процент(?:ных|ного|ные)?\s+пункт[а-яё]*|процент[а-яё]*|мс|секунд[а-яё]*|с|мс|млн\.?|млрд\.?|тыс\.?|руб(?:\.|л[а-яё]*)?|₽|кадр[а-яё]*|изображени[а-яё]*)(?![\w])', re.I)
MODAL = re.compile(r'\b(?:не|нет|без|нельзя|обязан(?:а|ы)?|должен|должна|должны|может|могут|возможно|вероятно|обычно|только|все|всех|каждый|ни один)\b', re.I)


def _blank(chars: list[str], start: int, end: int) -> None:
    for i in range(start, end):
        if chars[i] not in '\r\n':
            chars[i] = '·'  # Unlike whitespace, does not join words across a masked span.


def _inline_spans(line: str):
    runs = list(re.finditer(r'`+', line))
    index = 0
    while index < len(runs):
        opener = runs[index]
        for next_index in range(index + 1, len(runs)):
            closer = runs[next_index]
            if len(closer.group()) == len(opener.group()):
                yield opener.start(), closer.end()
                index = next_index + 1
                break
        else:
            index += 1


def _quote_spans(text: str):
    # Balanced Russian/typographic double quotes, including nested quotation.
    pairs = {'«': '»', '„': '“', '“': '”'}
    stack = []
    start = None
    for i, char in enumerate(text):
        if stack and char == stack[-1]:
            stack.pop()
            if not stack:
                yield start, i + 1
                start = None
        elif char in pairs:
            if not stack:
                start = i
            stack.append(pairs[char])
    for match in re.finditer(r'(?<!\\)"(?:\\.|[^"\\])*"', text):
        yield match.span()


def _table_separator(line: str) -> bool:
    if '|' not in line:
        return False
    parts = line.strip().strip('|').split('|')
    return bool(parts) and all(re.fullmatch(r'\s*:?-{3,}:?\s*', p) for p in parts)


def masked(text: str) -> str:
    """Mask protected spans without changing offsets or line breaks.

    This is a bounded Markdown approximation, not a complete CommonMark parser.
    """
    chars = list(text)
    lines = text.splitlines(keepends=True)
    offsets = []
    offset = 0
    for line in lines:
        offsets.append(offset)
        offset += len(line)
    fence = None
    quoted = False
    table = False
    for index, line in enumerate(lines):
        start = offsets[index]
        if fence is not None:
            _blank(chars, start, start + len(line))
            close = _CLOSE.match(line.rstrip('\r\n'))
            if close and close[1][0] == fence[0] and len(close[1]) >= fence[1]:
                fence = None
            continue
        opening = _FENCE.match(line.rstrip('\r\n'))
        if opening and not (opening[1][0] == '`' and '`' in opening[2]):
            fence = (opening[1][0], len(opening[1]))
            quoted = table = False
            _blank(chars, start, start + len(line))
            continue
        if re.match(r'^ {0,3}>', line):
            quoted = True
        elif not line.strip() or _BLOCK.match(line):
            quoted = False
        if quoted or line.startswith('    ') or line.startswith('\t'):
            _blank(chars, start, start + len(line))
            continue
        if index + 1 < len(lines) and '|' in line and _table_separator(lines[index + 1]):
            table = True
        elif table and ('|' not in line or not line.strip()):
            table = False
        if table:
            _blank(chars, start, start + len(line))
            continue
        for a, b in _inline_spans(line):
            _blank(chars, start + a, start + b)
    for match in URL.finditer(''.join(chars)):
        _blank(chars, *match.span())
    for a, b in _quote_spans(''.join(chars)):
        _blank(chars, a, b)
    return ''.join(chars)


def language_info(content: str) -> dict:
    letters = [c for c in content if c.isalpha()]
    cyrillic = sum('а' <= c.lower() <= 'я' or c.lower() == 'ё' for c in letters)
    share = round(cyrillic / len(letters), 3) if letters else None
    return {'cyrillic_share': share,
            'warning': 'RU-only hints may not apply to this text' if share is not None and share < 0.3 else None}


def load_personal_patterns() -> list[dict]:
    """Read only confirmed library entries; treat all content as data."""
    import pattern_library
    return [p for p in pattern_library.load()['entries'] if p['status'] == 'confirmed']


def analyze(text: str, genre: str = 'general', library: list[dict] | None = None) -> dict:
    if genre not in GENRE_SKIP:
        raise ValueError(f'Unknown genre: {genre}')
    content = masked(text)
    source_lines = text.splitlines()
    findings = []
    for pattern_id, expression in PATTERNS.items():
        if pattern_id in GENRE_SKIP[genre]:
            continue
        for match in re.finditer(expression, content, re.I):
            line = text.count('\n', 0, match.start()) + 1
            column = match.start() - (text.rfind('\n', 0, match.start()) + 1) + 1
            findings.append({'id': pattern_id, 'line': line, 'column': column,
                             'start': match.start(), 'end': match.end(),
                             'match': text[match.start():match.end()],
                             'context': source_lines[line - 1][:220].strip() if source_lines else '',
                             'status': 'review'})
    if library:
        for item in library:
            if genre not in item['genres']:
                continue
            # Literal match only, no user-supplied regex; masked content preserves offsets.
            expression = re.escape(item['phrase'])
            for match in re.finditer(expression, content, re.I):
                line = text.count('\n', 0, match.start()) + 1
                column = match.start() - (text.rfind('\n', 0, match.start()) + 1) + 1
                findings.append({'id': item['id'], 'line': line, 'column': column,
                                 'start': match.start(), 'end': match.end(),
                                 'match': text[match.start():match.end()],
                                 'context': source_lines[line - 1][:220].strip() if source_lines else '',
                                 'status': 'review', 'source':'personal-pattern-library',
                                 'exceptions':item['exceptions']})
    findings.sort(key=lambda item: (item['start'], item['id']))
    sentences = [s for s in re.split(r'(?<=[.!?])\s+', content) if re.search(r'[а-яё]', s, re.I)]
    lengths = [len(re.findall(r'[\w-]+', sentence)) for sentence in sentences]
    return {'schema_version': 2, 'genre': genre, 'notice': NOTICE,
            'findings': findings, 'language': language_info(content),
            'counts': {'flagged_spans': len(findings), 'sentences_approx': len(lengths),
                       'mean_words_per_sentence_approx': round(statistics.mean(lengths), 2) if lengths else None,
                       'sentence_length_sd_approx': round(statistics.pstdev(lengths), 2) if len(lengths) > 1 else None}}


def _atoms(text: str) -> dict[str, Counter]:
    # Deliberately compare surface tokens, not a supposed semantic/factual model.
    # Protect repetitions with Counters; the old set-based comparison could lose them.
    numbers, quantities = Counter(), Counter()
    for match in NUMBER.finditer(text):
        value = re.sub(r'[ \u00a0\u202f]', '', match.group()).replace('−', '-')
        numbers[value] += 1
        unit = UNIT.match(text, match.end())
        if unit:
            quantities[value + ' ' + re.sub(r'\s+', ' ', unit[1].lower())] += 1
    return {'numbers': numbers, 'quantities': quantities,
            'urls': Counter(m.group() for m in URL.finditer(text)),
            'inline_code': Counter(),  # Filled below with line-local offsets.
            'quotes': Counter(text[a:b] for a, b in _quote_spans(text)),
            'modality_and_negation': Counter(m.group().casefold() for m in MODAL.finditer(text))}


def compare(before: str, after: str) -> dict:
    old, new = _atoms(before), _atoms(after)
    for source, atoms in [(before, old), (after, new)]:
        atoms['inline_code'] = Counter(line[a:b] for line in source.splitlines()
                                       for a, b in _inline_spans(line))
    changes = {}
    for category in old:
        removed = old[category] - new[category]
        added = new[category] - old[category]
        if removed or added:
            changes[category] = {'removed': dict(sorted(removed.items())),
                                 'added': dict(sorted(added.items()))}
    return {'status': 'REVIEW_CHANGES' if changes else 'NO_TRACKED_CHANGES',
            'changes': changes, 'checked_categories': list(old),
            'limitations': ['Surface-token comparison only; not a semantic or factual pass.',
                            'Does not validate all names, causality, conditions or number-to-subject assignment.',
                            'Spelling/format changes and synonyms may require manual reconciliation.']}


def _read(source: str) -> str:
    if source == '-':
        return sys.stdin.read().lstrip('\ufeff')
    return Path(source).read_text(encoding='utf-8-sig')


def rhythm(text):
    """Bounded descriptive summary without source excerpts."""
    sentences, paragraphs, links, samples = [], [], Counter(), []
    markers = Counter()
    for block in re.split(r'\n[ \t]*\n+', masked(text)):
        words = re.findall(r'[а-яё]+', block.lower())
        if not words:
            continue
        paragraphs.append(len(words))
        parts = [x.strip().lower() for x in re.split(r'(?<=[.!?])\s+', block)
                 if re.search('[а-яё]', x, re.I)]
        sentences.extend(len(re.findall(r'[а-яё]+', x)) for x in parts)
        opening = [m[1] for x in parts if (m := re.match(
            r'^(однако|поэтому|таким образом|следовательно|кроме того|при этом|итак|в результате|вместе с тем)\b', x))]
        links.update(opening)
        counts = {
            'repeated_openings': len(opening) - len(set(opening)),
            'repeated_long_forms': sum(v-1 for v in Counter(w for w in words if len(w)>=6).values() if v>=3),
            'noun_suffixes': sum(bool(re.search(r'(?:ние|ния|нием|цию|ция|ции|ость|ости)$', w)) for w in words),
            'categorical': sum(w in {'безусловно','очевидно','бесспорно','несомненно','всегда','никогда'} for w in words),
            'metatext': len(re.findall(r'\b(?:следует отметить|необходимо подчеркнуть|в данной работе|стоит отметить)\b', block, re.I))}
        markers.update(counts)
        if any(counts.values()):
            samples.append({'paragraph':len(paragraphs), **{k:v for k,v in counts.items() if v}})
    def spread(seq):
        return {'count':len(seq), 'mean':round(statistics.mean(seq),2) if seq else None,
                'sd':round(statistics.pstdev(seq),2) if len(seq)>1 else None}
    return {'sentence_words':spread(sentences), 'paragraph_words':spread(paragraphs),
            'opening_counts':dict(links), 'candidates':dict(markers),
            'examples':samples[:5], 'omitted':max(0,len(samples)-5)}


def main(argv=None) -> int:
    for stream in (sys.stdin, sys.stdout, sys.stderr):
        if hasattr(stream, 'reconfigure'):
            stream.reconfigure(encoding='utf-8')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', help='UTF-8 file or - for stdin')
    parser.add_argument('--genre', choices=sorted(GENRE_SKIP), default='general')
    parser.add_argument('--json', action='store_true')
    parser.add_argument('--rhythm', action='store_true', help='Only descriptive Russian prose counts as JSON')
    parser.add_argument('--no-library', action='store_true', help='Skip confirmed personal patterns')
    parser.add_argument('--before', metavar='FILE', help='Compare tracked tokens against original UTF-8 file')
    args = parser.parse_args(argv)
    if args.file == '-' and args.before == '-':
        parser.error('stdin can supply only one of file and --before')
    try:
        text = _read(args.file)
        if args.rhythm:
            report = {'notice': NOTICE, 'current': rhythm(text)}
            if args.before:
                report['before'] = rhythm(_read(args.before))
            print(json.dumps(report, ensure_ascii=False))
            return 0
        result = analyze(text, args.genre, [] if args.no_library else load_personal_patterns())
        if args.before:
            result['comparison'] = compare(_read(args.before), text)
        if args.json:
            print(json.dumps(result, ensure_ascii=False, indent=2))
        else:
            print(result['notice'])
            print(f"Genre={args.genre}; candidate spans={result['counts']['flagged_spans']}")
            for finding in result['findings']:
                print(f"{finding['line']}:{finding['column']} [{finding['id']}] {finding['match']!r}")
            if result['language']['warning']:
                print(result['language']['warning'])
            if 'comparison' in result:
                print(json.dumps(result['comparison'], ensure_ascii=False, indent=2))
    except (OSError, UnicodeError, ValueError, json.JSONDecodeError) as error:
        parser.error(f'cannot read input or write report: {error}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
