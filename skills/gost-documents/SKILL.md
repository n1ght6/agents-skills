---
name: gost-documents
description: "Format or check Russian coursework and diploma projects (курсовая, диплом, ВКР) in DOCX or PDF when a university method guide, template, or GOST requirements apply. Covers academic layout, numbering, references, and formatting audits."
---

> Internal procedure, normally selected by the domain owner. Use directly only on explicit user invocation or as a narrow, safe fallback. Keep the authorized scope and permissions; do not start another owner.


# Coursework and diploma formatting

## Establish the requirements

- Determine the work type, institution, department or program, applicable year, requested format, and whether the task is formatting, audit, or both. Start with the supplied methodology, official template, or assignment. If identified but missing, seek the relevant official university material before asking. Do not infer requirements from an unrelated department or an older guide.
- Extract a checklist with a source and clause or page for every requirement. Record distinctions between coursework and ВКР, formal requirements and illustrative samples, and sections with overrides. When mandatory sources conflict, identify the conflicting requirements and resolve them using documented precedence or ask for the material decision. Continue independent checks while it is open.
- Check the scope, status and amendments of cited standards in the [Rosstandart catalogue](https://protect.gost.ru/). [ГОСТ 7.32-2017](https://protect.gost.ru/gost/details/7d280e43-7036-4a69-8e6e-d15867028343) concerns research reports. Apply its provisions to a student work when the institution or the brief adopts them. Treat [bibliographic descriptions](https://protect.gost.ru/gost/details/389dfd5a-535a-458a-81c3-14b729b1cee1) and bibliographic citations as separate checks. Use the institution's designated rule for each, including any examples for online sources.
- If only “по ГОСТу” is supplied and no applicable methodology can be found, prepare a draft with a named provisional profile where practical. Report the assumptions and requirements that remain unverified. Avoid a blanket compliance verdict.

After conversion or a title-page change, use [final pagination checks](../document-quality/references/rendered-checks.md#pagination) if relevant.

## Apply and verify the profile

1. Check the title page against the supplied form. Preserve confirmed names, affiliations, topic, signatures and dates. Identify missing fields without filling them with fabricated details. Check required sections, order, numbering, appendices and their references.
2. For editable work use the available DOCX editor and render workflow (Word, LibreOffice, python-docx plus renderer, or host capability; no assumed tool names). Check page geometry and section breaks, heading hierarchy, paragraph and list styles, pagination and first visible number, table headers and continuations, captions, formulas and cross-references. Use Word styles and fields where supported. Update the contents and cross-reference fields using the available editor or report what still requires a field refresh. Preserve content, tables, formulas, and source data during format-only work.
3. When both DOCX and PDF are requested, export the PDF from the verified editable master where possible. Use an available PDF renderer and visual inspection; disclose missing capabilities. Check rendered title, contents, section starts, pages with dense tables or figures, and appendices. After formatting changes, inspect all pages for new breaks, clipping, or orphaned labels. Verify links and bibliographic metadata against the available sources.
4. For audit-only work, return findings with requirement and source, location, actual state, and proposed correction. For formatting, summarize checks and unresolved items with the same traceability. For PDF-only inputs, separate visible page checks from DOCX internals that cannot be verified.

For relevant nontrivial work only, see [targeted method](references/v5-profile.md).

