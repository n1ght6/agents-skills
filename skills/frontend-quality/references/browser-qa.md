> Local Codex edition, 2026-12-18. Adaptation or companion guidance for [anthropics/skills](https://github.com/anthropics/skills/tree/ca45fc496a3436251f191354091d557da31c15b5). Local changes include routing, scope and verification guidance. Apache-2.0 terms for upstream material.

# Responsive and interaction checks

Establish critical routes, intended devices, supplied design reference and available non-destructive states. Record URL, build if known, browser, viewport width and height, state and screenshot/test reference.

Start with relevant phone, tablet and desktop sizes (390, 768 and 1366 px are useful starting points, not required presets). Inspect intermediate widths and neighbors of declared CSS breakpoints: N-1, N, N+1. For a suspicious range use a bounded sweep or narrow down the failure boundary. Look for overflow, clipped/nowrap text, fixed columns and scrollWidth exceeding clientWidth; intentional scrolling is not automatically defective.

Exercise the important journey and relevant failure states: empty/loading/error/success, validation, long localized content, tables, menus and modals. Check tab order, visible focus, focus restoration, escape behavior, back/forward, error recovery and feedback where relevant. Do not submit purchases, send messages or make other consequential changes just to test a flow without authorization.

Compare a reference and implementation at matching content, viewport and state; check fonts and missing assets before interpreting differences. Use DOM checks, console/network observations and existing accessibility tools as supporting evidence, not certification.

Group issues by cause with representative route/state/width evidence. Call a defect introduced only when a baseline demonstrates it. In fix mode rerun the same failing cases, relevant neighboring widths and shared components after the final edit. Report exactly which routes/states were covered, what was visual versus exercised behavior, and what was not assessed. With screenshots alone, unseen widths and interactions remain unassessed.
