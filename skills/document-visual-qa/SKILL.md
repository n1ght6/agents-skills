---
name: document-visual-qa
description: "Internal stage for rendered document verification and structural DOCX inspection; selected by document-production or explicit request."
---

> Internal procedure, normally selected by the domain owner. Use directly only on explicit user invocation or as a narrow, safe fallback. Keep the authorized scope and permissions; do not start another owner.

# document-visual-qa

Run only the procedure the caller selected. Return the evidence, what remains unverified, and when to stop or escalate. Stay within the caller’s scope; do not select or start another owner.

Use actual available renderer (Word/LibreOffice or host tools) and inspect real PDF/pages if available. Check headings, text flow, breaks, tables, captions, page numbers, links, fonts and margins as relevant. For DOCX, `scripts/inspect_docx.py FILE` inventories actual OOXML structure without editing; compare to source-backed requirements. XML is not a renderer: for example, a DOCX table can have valid OOXML but still overflow on a rendered page. The structure alone cannot prove visual fit or field values. Record coverage and limitations, fix material issues only if authorized. GOST profiles come from user/institution, never defaults masquerading as compliance.

For exported documents with a contents page, see [pagination checks](../document-quality/references/rendered-checks.md#pagination).
