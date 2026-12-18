# Impact And Sequencing

For nonlocal changes use a dependency order: contracts and migration before consumers, then integration checks. Record rejected alternative and why, only for consequential decisions. Example: a schema rename needs reader/writer compatibility tests; splitting by arbitrary files obscures dependencies.
