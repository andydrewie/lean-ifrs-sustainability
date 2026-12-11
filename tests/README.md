# A control for the conflict test

Imagine two lamps at one instant. Each can be lit or dark independently. That gives four possible panels. Keep the first test fixed and change the lamp named in the second test.

| First test | Second test | Can both hold? |
| --- | --- | --- |
| Left lamp lit | Left lamp dark | No. All four panels fail at least one test. |
| Left lamp lit | Right lamp dark | Yes. The panel with its left lamp lit and its right lamp dark satisfies both. |

Lean proves the four panels exhaust this synthetic domain. It uses the [generic search theorem](../ReviewLogic.lean) to rule out every witness in the first case. For the second case it supplies a witness and proves the search finds a solution. The control uses no reporting standards or reporting assumptions. [Control definitions and proofs](MethodControls.lean)

From the repository root, use the [pinned Lean version](../lean-toolchain) and run:

```sh
sh tests/check.sh
```
