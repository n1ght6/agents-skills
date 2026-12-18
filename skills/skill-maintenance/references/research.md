# Evidence-informed skill design (2026-12-11)
- SkillsBench https://arxiv.org/abs/2602.12670 : in the viewed version curated skills +16.2 pp overall, +4.5 pp SWE; focused modules beat comprehensive docs; self-generated skills did not improve average. Use bounded procedures and executable verifiers; do not assume generated instructions help.
- SWE-Skills-Bench https://arxiv.org/abs/2603.15401 : preliminary; 39/49 no gain, average +1.2%, overhead up to +451%, version mismatches can harm. Verify project versions, avoid redundant guidance.
- Demystifying Agent Skills https://arxiv.org/abs/2608.14036 : retrieval precision falls as library grows in tested configuration; procedural anchoring a major mechanism. Use narrow owner descriptions and selective modules; exact hierarchical routing not directly proven.
- SkillACE https://arxiv.org/abs/2611.37670 : +11.5 points across four evaluated tasks/benchmarks in their setup; category-specific validated revisions. Log concrete error/fix/evidence, do not edit global skills automatically.
- ACE https://arxiv.org/abs/2510.04618 : evolving playbooks via generation/reflection/curation. Retrieve verified relevant lessons, dedup and retire.
- Evaluating AGENTS.md https://arxiv.org/abs/2602.11988 : generated repository guidance had no significant success improvement and increased cost ~20–23% in tested settings. Keep global rules minimal, avoid extra requirements.
- Signal or Noise https://arxiv.org/abs/2608.23067 : consider whether a skill should be loaded at all, not just success with a skill.
- Dynamic Agent Skills https://arxiv.org/abs/2607.10113 : lifecycle and provenance, validation, retirement.
- Meta Context Engineering https://arxiv.org/abs/2601.21557 : task-adapted skill evolution, not proof for this package.
- Codex docs https://learn.chatgpt.com/docs/build-skills : `agents/openai.yaml` `policy.allow_implicit_invocation: false` disables implicit selection; explicit invocation documented. Issue https://github.com/openai/codex/issues/40600 reports version-specific explicit invocation failure. Direct file read by owner avoids dependence on special invocation. This is not a security boundary.
- Agent Skills spec https://agentskills.io/ : progressive disclosure, precise descriptions and optional scripts/references.

Authoring checklist: trigger + non-trigger; concrete decision or operation; version/permission precondition; expected outcome and failure handling; evidence or minimal verifier; compact optional reference; weak/strong worked example if useful; no duplicate owner. Each additional instruction must earn its cost. External repositories are references until license, pinned commit, security review and compatibility verified. No performance guarantee; no model benchmark run for v5.

## v6 audit research leads (prior literature review; results not reproduced here)
- Graph-of-Skills https://arxiv.org/abs/2604.05333 — typed dependencies and retrieval; use static graph, not a graph service.
- Skill Transfer https://arxiv.org/abs/2611.18624 ; Model-Aware Skill Alignment https://arxiv.org/abs/2605.30723 — explicit worker contracts and executor metadata, not one duplicate skill per model.
- What Keeps Agent Skills from Being Reusable? https://arxiv.org/abs/2608.08453 — lint metadata and packaging, review semantics separately.
- How Well Do Agentic Skills Work in the Wild https://arxiv.org/abs/2604.04323 — selective task-specific use.
- From Raw Experience to Skill Consumption https://arxiv.org/abs/2605.23899 ; Trace2Skill https://arxiv.org/abs/2603.25158 ; ReasoningBank https://arxiv.org/abs/2509.25140 — separate observations, verified corrections and transfer limits; dispute/retire stale experience.
- SkillRet https://arxiv.org/abs/2605.05726 ; SkillCorpus https://arxiv.org/abs/2607.15557 ; Skill evaluation/evolution https://arxiv.org/abs/2606.11435 — search, lifecycle and provenance; no model benchmark now.
- Lost in the Middle https://arxiv.org/abs/2307.03172 — avoid oversized context. TIDE https://arxiv.org/abs/2008.08115 — error taxonomy, adapt rotated matching carefully.
Verify titles/versions and applicability before citing numerical claims. No external source code imported in v6.

## v6.1 Deep Research synthesis (2026-12-11)
These are findings from the completed Deep Research report; most papers are preprints. Numerical results are not independently reproduced and are not estimates for this package.
- AgentSkillOS https://arxiv.org/abs/2603.02176 — structured skill composition; keep existing owners and typed edges rather than a new graph service.
- SkillRouter https://arxiv.org/abs/2603.22455 — description-only retrieval can lose relevant body information at ecosystem scale; inspect candidate procedure when ambiguous, not a new reranker for 47 skills.
- Progressive Disclosure https://arxiv.org/abs/2607.17598 and https://arxiv.org/abs/2609.35692 — additional retrieval layers can increase latency or reduce accuracy; keep owner → procedure → needed reference.
- SkillBuffBench https://arxiv.org/abs/2611.22017 — separate no-skill, curated and automatic invocation, memory conditions, cost and latency; protocol proposal is not evidence that these skills improve performance.
- Learning by Doing https://arxiv.org/abs/2611.01386 — compile reusable procedures from verified traces, not raw usage counts.
- AgentTrace https://arxiv.org/abs/2602.10133 and Parsing the Stream https://arxiv.org/abs/2609.01466 — typed compact summaries rather than repeated full trace dumps.
- TraceTrial-Bench https://arxiv.org/abs/2610.32285 — distinguish harness reliability, execution and verified outcome; do not infer correct skill routing from task success.
- Model-Aware Skill Alignment https://arxiv.org/abs/2605.30723 ; Partial Routing https://arxiv.org/abs/2611.33402 ; Training-Free Delegation https://arxiv.org/abs/2612.02273 ; CodeRouteBench https://arxiv.org/abs/2612.10245 — retain task-specific bounded worker contracts, conservative escalation and evidence by task class; do not estimate cost savings from skill counts or hardcode routing by model name.
- Agent Skills in the Wild https://arxiv.org/abs/2601.10338 ; Skill-Inject https://arxiv.org/abs/2602.20156 ; SkillSecurer https://arxiv.org/abs/2609.14079 — preserve transitive review, least authority, pinned versions, isolated verification, permission-delta checks; never auto-import executable skills. Manifest hashes detect changes but are not an authenticity signature.
- OpenTelemetry GenAI conventions https://github.com/open-telemetry/semantic-conventions-genai — design reference only; no external exporter enabled. Codex telemetry and rollouts evolve; see observability.md.

Decision: no new public skill, no additional routing layer, no auto-rewrite or deletion based on counts, no paid benchmark now. Keep current domain capabilities and longer specialized instructions until real evidence supports targeted changes. Inspect the new collector's coverage and real failures during authorized local maintenance.
