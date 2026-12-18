# Editing instructions for execution, not conversational style

Use this method only for requested instruction editing or a clarity issue found during maintenance. Do not rewrite a working skill solely to make its voice uniform. No new workflow, service or model call is required.

1. Read the exact current text, adjacent references, activation metadata and any governing policy. Identify what the instruction is meant to achieve, where the reader might choose the wrong action, and whether the ambiguity matters.
2. Freeze the commitments: actor and task owner, trigger/non-trigger, preconditions, permission and read-only gates, obligations, negation, quantifiers, stop conditions, acceptance, code, identifiers, paths, units, citations and examples that already carry evidence. A wording edit does not authorize a policy change.
3. Use sibling `prose-unslop/SKILL.md` and its fidelity checks for English; use `humanizer-ru/SKILL.md` and semantic fidelity for Russian. For mixed passages preserve the original language and technical identifiers. Do not use detector scores, invent personal feedback, or change the user's pattern library automatically.
4. State the actor, action and decision condition plainly. Prefer a specific verb to an abstract slogan. Keep formal schemas, commands and precise technical terminology. Use a short list when order matters; do not force the same headings into every skill. Avoid weakening must/only if/never into general advice. Keep security and scope restrictions near the action they govern.
5. Add an example only when it clarifies a meaningful decision, a boundary, a failure or a recovery. Mark illustrative examples as such; they are not observed task history or proven performance. Long examples belong in a relevant reference, read on demand. Do not add a second routing layer or repeat general rules in every example.
6. Compare the edited passage against its original meaning and dependent references, review the actual diff, and restore any lost requirement or exception. Check frontmatter, invocation metadata, graph and links; run relevant offline tests. Structural checks are not a semantic oracle. Preserve the previous version and use a revision marker for honest observability comparisons. At most two edit/check passes by default; stop when the ambiguity is resolved or no meaningful improvement remains. Do not claim improved model performance without evidence.

## Illustrative contrasts

| Problem | Better instruction | Why |
|---|---|---|
| “Report scoped verification.” | State which check ran, what it covered and what remains unverified. | Gives a concrete output. |
| “Use the minimal useful subset.” | For a reproducible bug, use the debugging procedure and the relevant regression check; do not run the whole plan/refactor/review pipeline. | Shows the boundary. |
| “Ensure safety.” | Before deleting a file, check the exact authorized path, current identity, recoverable copy and required approval. | Names the checks; the complete cleanup contract still applies. |
| “Verify the model.” | For a parity check, use matched inputs and the same preprocessing; compare the named outputs and tolerances on both runtimes. | Specifies the comparison without inventing tolerance or permission. |

Do not turn examples into universal rules. For instance, a short review may be better with two precise findings than a full formatted report. A worker may need explicit ordered steps and fixtures; give those in the existing worker contract only when delegating. The frontier owner retains applicability and verification. Use the existing lesson journal for evidence-backed failures, not for untested editorial hypotheses.
