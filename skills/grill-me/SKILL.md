---
name: grill-me
description: "Stress-test an idea, hypothesis, strategy or plan through grounded critical analysis, or a decision interview when requested (grill me, прожарь мой план, задавай вопросы). Examine load-bearing assumptions, strongest objections, alternatives and falsifiable checks. A bare $grill-me invocation retains interview mode. No implementation is implied. Also use as a bounded decision gate when a requested implementation has consequential unresolved architecture or ML training choices not specified and not resolved by the existing project config."
---

> Internal procedure, normally selected by the domain owner. Use directly only on explicit user invocation or as a narrow, safe fallback. Keep the authorized scope and permissions; do not start another owner.


# Critique and decision interview

## Choose the mode from intent

- Analysis: "check/critique this idea", "find weaknesses", "проверь гипотезу". Produce a bounded critical assessment without forcing an interview. Ask only if an essential missing decision prevents useful analysis.
- Interview: "grill me", "задавай вопросы", or a bare $grill-me invocation. Map dependent decisions, ask consequential questions in prerequisite order, give a recommended answer with rationale, wait for answers, record choices and recompute the frontier. Do not answer on the user's behalf or treat elapsed time as agreement.
- Decision gate / незакрытые развилки: при реализации скрипта, ML-обучения,
  сложного пайплайна или архитектуры согласуй только существенное решение,
  если его не принял пользователь и оно не определено действующей конфигурацией.
  Не превращай это в полноценное интервью. См.
  [матрицу решений](references/implementation-decision-gates.md).
- Improvement: if asked to refine the proposal as well, use the analysis and settled decisions to deliver an improved proposal, clearly preserving unknowns. Output it in chat unless file editing is requested. Criticism alone leaves source files unchanged.

Read the repo and available evidence for discoverable facts before asking.
Запрос «реализуй обучение модели» сам по себе не означает разрешение придумать
training recipe; разрешение выполнить задачу — не согласие с новым scheduler,
LR, стратегией разморозки или режимом валидации. Distinguish intended proposal, current implementation and empirical assumptions. This skill examines the idea; prose/layout quality, code correctness and full source audits are different assignments.

## Critical analysis

For substantive uncertainty read [assumptions and objections](references/critical-analysis.md). Steelman the actual proposal, identify assumptions whose failure changes the decision, construct strong objections and the best rebuttal, compare realistic alternatives including the baseline, and state what evidence would change the conclusion. Select only relevant technical, operational, economic, adoption or scientific lenses. A hypothetical failure is not an observed defect.

In interview mode use this analysis to choose questions; do not dump a full report before each round. Record an unresolved assumption rather than forcing an arbitrary choice. Finish with settled decisions, remaining unknowns, acceptance/kill criteria and useful next checks. In analysis mode return the assessment directly. Avoid mandatory objection counts, panel votes, numerical confidence scores and persistent memory files.

If sources are missing, propose a discriminating check with cost/time bounds only when known; never invent an effect size or benchmark. Experiments, implementation, purchases, deployments, messages and repository writes require their own authorization. An interview or critique request alone grants none.

For improvement work default to at most two revision/check passes, stopping when material objections are addressed or further progress needs evidence or a user's decision. Rechecking your own proposal is not independent model agreement.

Adapted from [mattpocock/skills](https://github.com/mattpocock/skills), revision 4ae2317ddb22b046e26455e4f9c9b3aaaf62212d. Added methods: [quality integration](references/quality-provenance.md).

## Применение во время работы другого скилла

Во время `engineering-plan` или реализации открой
[implementation decision gates](references/implementation-decision-gates.md),
когда появляется **существенная и незаполненная** развилка. Вместо скрытого
предположения укажи, какое решение требуется, почему оно влияет на результат,
и предложи компактный набор осмысленных вариантов/рекомендацию. Если решение
блокирует архитектуру или дорогостоящий запуск, согласуй его **до** необратимой
реализации. При наличии действующего конфигурационного источника используй его,
а не повторяй вопрос. Если пользователь прямо сказал «решай сам», «сделай без
вопросов», применяй проектные defaults, фиксируй сделанные допущения и не
подменяй наблюдения догадками; отдельное разрешение может по-прежнему
требоваться для затратных/разрушительных внешних действий.

Не начинай длинное интервью из-за обычных параметров, которые уже заданы в
конфиге или которые можно разумно отложить до эксперимента. За один проход
задавай не больше нескольких связанных вопросов о решениях, влияющих на результат.

For relevant nontrivial work only, see [targeted method](references/v5-premortem.md).
