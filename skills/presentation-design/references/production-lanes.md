# Production lanes

- Native editable PPTX: use existing presentation tools (PptxGenJS, supported editor or artifact renderer), retain live text, shapes, charts, tables, notes and theme/master. Avoid converting from HTML or generated slide images when editability matters. If tooling cannot meet the contract, report the limitation; do not silently flatten.
- HTML: choose when interactive, browser-native or explicitly requested. Use local resources, print/export support, reduced motion and keyboard controls. Don't use a site-design skill to turn slides into a landing page. Avoid external CDNs and network by default.
- PDF: select when requested, render actual pages and preserve accessible text where possible. Maintain a source deck if asked.
- Image-first: only when low editability is acceptable; image generation is optional and for illustrations or concept exploration, not factual charts or text-heavy final slides. Never claim layered/editable output if flattened.
- Google Slides: use actual native workflow when authorized, not a local replacement for an existing deck.
- Review/storyboard: no artifact edit unless requested.

Record output lane and renderer, and why. Use native helpers for overlap, bounds and rendering; use visual QA only after real images. A format change, external publication or costly new toolchain needs explicit user authorization or existing permission.

Use the active format workflow to settle destination, template and rendering requirements. Resolve the bundled Codex runtime first. For authorized local authoring use the selected workflow and bundled Node and package directory when needed. For the CommonJS layout example set the discovered package directory as NODE_PATH for that process. Use bundled Python with Pillow for contact sheets. Verify a missing capability before proposing any download.
