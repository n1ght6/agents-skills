# Reader-facing documentation quality

Establish reader and task from current docs and implementation. Check whether the main action is findable, headings describe useful tasks, terminology matches code, examples use current interfaces, required caveats remain visible and linked instructions resolve. Trace consequential claims to code/config; an implemented behavior is not automatically the intended contract.

Record location, evidence, consequence and minimal fix for actual defects. Avoid generic style edits when the documentation already serves its reader. Preserve commands, identifiers, configuration names, units, security constraints and source links; never publish secret values or token-bearing URLs.

In edit mode use a recoverable diff, improve sequence/navigation and paragraph clarity, then verify touched factual claims against current implementation. Run relevant safe examples/check links when feasible; commands that mutate external systems require existing authorization. Flag unexercised examples. Default to at most two fix/check passes, stopping earlier when scoped issues are resolved or further changes add no benefit. Return changed docs, a concise change summary and checks actually performed. Format-specific layout work follows its own file skill.
