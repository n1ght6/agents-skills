# Design-system handoff
Return a compact spec, optionally JSON in the deck working folder only. This is a contract, not mandatory new files.

- Concept: style ID, audience, one-sentence intention, why it fits, one rejected direction.
- Tokens: background / ink / muted / accent / secondary / rule; contrast checked for actual pairings; accent may not be a text color. Prefer 1–2 active accent hues, allow categorical chart exceptions. Do not rely on color alone.
- Typography: heading/body/mono roles, weight, tracking, line height, size range and fallback with required glyph coverage. Verify installed fonts; no automatic font downloads. For Russian use an available Cyrillic family (e.g. PT Sans/Serif, Noto Sans/Serif, Arial) and inspect real glyphs. Typical 16:9 projected deck: 30–52 pt headline, 18–26 pt body, 12–16 pt source notes only if readable at intended size; no universal hard minimum independent of viewing context.
- Grid: 12 columns or another justified grid, safe margins, gutters, baseline/spacing increments; normalized coordinates are layout anchors, not locked templates. Keep meaningful alignments.
- Motif: one recurring subject-relevant device (e.g. crop frame, index marks, ruled annotation) and its restrained use. Specify what not to use.
- Images: aspect, crop, visual consistency, contrast overlay if needed, asset provenance. Charts: axes, annotation, units, accessible contrast, emphasis.
- Layout sequence: opening, typical, dense, section transition, conclusion; list semantic archetypes. Record intentional variations (e.g. dark chapter openers).
- Actual prototype outcome and format tradeoffs. Check brand constraints and do not claim a visual result without a render.
