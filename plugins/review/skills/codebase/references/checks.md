# Codebase checks

Evaluate every numbered check. Record pass, fail, or n-a. Report only fails. Finding ID is `codebase-<n>-<path>[:symbol]`. Skip a check the tree cannot fail.

Agents copy the nearest example, search the tree, and follow whatever the repo can check. Move a prose rule into structure, a type, a lint, a hook, or CI. Keep comments and instruction files for judgment the code cannot hold.

1. **Nearest sample.** Keep one current sample next to the work. Delete leftover APIs, compatibility wrappers, unused fallback paths, stub files, and dead code.
2. **Exact names and visible errors.** Functions, variables, and errors need unique names. Flag `utils`, `helpers`, `Card2`, `V2`, `Old`, or `Copy`. Console output needs a stable phrase. A failure stays visible. An empty catch or an ignored error result is a finding. An impossible state throws at once instead of falling back to a default. A switch or match over variants is exhaustive.
3. **Names are the map.** Folder, file, and symbol names show where a feature lives. Use the same words in the feature name, files, and functions.
4. **Lean searchable tree.** Keep generated files, build output, logs, large data, old exports, and second experiments out of the committed tree.
5. **File size.** Count source, tests, and styles. Skip docs, generated files, lockfiles, fixtures, and snapshots. Flag widespread files over 400 lines.
6. **Referenced shared modules.** Import a shared module at each use. The same helper written again in two or more places is a finding.
7. **Readable repo state.** The working tree holds the current task. Commits are small and say what changed. Skip when there is no git history.
8. **One schema.** One type or model plus its validator in one module. Parse untyped input once at the boundary. A state the domain does not allow must be impossible to store. Parse and check inputs at the boundary. Reject a value the contract does not allow.
9. **Instruction file.** Short, at the root, plus one per project. Say only what the code cannot. Every path, script, and command it names must exist.
10. **Done command and proof.** Document the done command and a fast check for one file or package. Also name how to prove runtime behavior: an end-to-end check, a verification skill, or a feature map. A successful compile is not proof.
11. **Hard rules are checked.** Encode each rule in structure, then a type, then a lint or test, and only then a doc. Each "never" or "must" has a check that prints the rule and the fix.
12. **Minimal prose.** Delete comments that restate the code. Keep a comment only for a judgment the code cannot hold.
13. **One owner per state.** One module writes each piece of state.
14. **Low reader load.** A one-caller wrapper that only forwards the call, a pass-through layer, or hidden mutable state is a finding.
15. **Model the domain.** Replace a growing chain of conditions, or booleans that must stay in sync, with a type, a map, or a state machine.
16. **Tests check behavior.** A test checks what a caller can see. Mocking everything, asserting private call order, sleeping, or skipping the assertion is a finding.
17. **Complex function.** A long body, deep nesting, or many parameters is a finding. A boolean flag parameter that switches behavior is a finding.
18. **Circular dependencies.** Modules that import each other, directly or through a chain, are a finding.
19. **Duplicated code.** Copy-pasted blocks and a magic value repeated in several places are a finding. Item 6 covers a helper written twice.
20. **Dead flags and branches.** A feature flag or branch that is always true or always false is a finding.
21. **Mixed responsibilities.** A module that changes for unrelated reasons is a finding.
22. **Layer boundary.** A module imports a layer it must not, or reaches into another module's internals. An external service SDK is called from one module only. Skip the layer part when the repo has no layers.
23. **Release resources.** Whoever opens a file, connection, timer, or subscription closes it, including on the error path.
24. **Shared mutable data.** Shared mutable data that two tasks can write is checked for lost updates. Shared mutable state that two tasks can write is a finding unless one owner serializes access.
25. **Inheritance tax.** Deep inheritance used only to share code is a finding. Prefer composition.
