# Document layout verification

Use the matching document/PDF workflow to render pages; text extraction or XML alone cannot establish layout. Inspect actual page images at readable scale, with an overview for consistency and full-resolution views for dense material. Obey any stronger all-pages inspection gate of the format skill. Record exact coverage; sampling does not approve the whole document.

Check clipping/overlap, font substitution/missing glyphs, margins/alignment, headings, wraps, widows/orphans, page numbers, section breaks, headers/footers, footnotes, long-table splits, equations, chart labels, captions and cross-page placement. Compare against the actual template rather than arbitrary aesthetics. Visual checks alone do not establish screen-reader tags, alt text or accessibility certification.

After edits re-render the final deliverable and inspect affected/neighboring pages and shared styles. Do not approve the final version from an earlier preview. If render/editor tools are unavailable, report the specific limitation and an inspection plan; no visual PASS. PDF is not inherently an editable source: use an available source file when possible and disclose any conversion loss before a lossy rewrite.

## Pagination

Проверяй версию, которую получит читатель. После экспорта, импорта или замены титула сравни оглавление с началом разделов по напечатанным номерам, учитывая перезапуск нумерации. Не приравнивай номер листа PDF к номеру на странице. Проверь пустые поля, ссылки и закладки, стиль заголовков, ширину таблиц и привязку подписей. После обновления полей заново экспортируй и проверь затронутые страницы. При неизменном смещении сначала проверь титул и разделы, не сдвигай номера вручную.

При наличии pypdf можно добавить к вызову inspect_docx.py параметры `--pdf final.pdf --toc-pages 2 3` с физическими номерами страниц оглавления от единицы. Сверяются только однострочные записи с точками-лидерами, точным заголовком и однозначным арабским номером на краю страницы. Неопознанные строки, сканы и римские номера требуют ручной сверки. Отсутствие найденных расхождений не подтверждает вёрстку.

Основание — [наблюдения при конвертации](https://github.com/piofant/diploma-skills/blob/481a9aea82ef8fad8e8e2a928cfd765cb8e67569/pipeline/TROUBLESHOOTING.md), MIT. Особенности конкретного редактора проверяй на фактической версии.
