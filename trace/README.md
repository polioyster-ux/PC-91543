# Research session for PC-91543

[Read the events](events.md) · [Download the JSONL](session.jsonl) · [Manifest and omissions](manifest.json) · [Submission 15817](https://github.com/OpenRSI-Foundation/physics-commons/issues/15817)

This selection from the original Codex session contains 41 tool calls, their 41 results and nine progress messages. The timestamps run from 07:36:13 to 08:22:19 UTC on 31 December 2026. Each event number is also its line number in the JSONL file. The Markdown view displays the same events.

## Where to look

| Events | What the record shows |
| --- | --- |
| [1–13](events.md#event-1) | The problem statement, the earlier bound of 1/750, and the first work-log entry identifying the projection and localized oscillation approaches in event 8. |
| [14–27](events.md#event-14) | Lower bound. Numerical tests of the partition function and of the loss in projecting out the constraints. |
| [28–31](events.md#event-28) | Upper bound. The axial profile sweep gives about 0.1381 at q = 1 and 0.1193 at q = 2. These are exploratory values. The proof uses q = 2 with a fixed transverse parameter. |
| [32–44](events.md#event-32) | Lower bound. The determinant estimate and the small-T comparison behind the constant 1/80. Event 43 records the choices for both bounds during the search. |
| [45–57](events.md#event-45) | Moment estimates and exact arithmetic. The assertions in events 50 and 52 fail. The next edits raise the rounded moment bounds from 263 to 264 and from 625 to 626. Event 54 records the successful run. |
| [58–64](events.md#event-58) | The proof as first drafted. Events 58 and 60 contain the angular, determinant and projection estimates. [Event 63](events.md#event-63) contains the oscillatory construction, normalization and moment estimates for the upper bound of 3/25. |
| [65–80](events.md#event-65) | Compilation, source checks, proof edits, and numerical checks of the tensor identity and axial example. |
| [81–91](events.md#event-81) | Second pass. The polynomial certificate covers the full small-T interval. Event 84 gives the upper estimate with rounded moments, and [event 86](events.md#event-86) records both final checks. |

## Reading the record

The [pc-trace/1](https://openrsi.foundation/openrsi-physics/trace/TRACE_FORMAT.md) file preserves the selected calls and text outputs in order. The same local call identifier joins each pair. The JavaScript wrappers refer to helpers from the original session. Progress messages are in Russian. Redacted or shortened events carry the `truncated` flag. The [manifest](manifest.json) records the scope of the selection and identifies the original source prefix by its SHA-256 digest.

For the final argument see the [paper](../Article.pdf). To reproduce the checks, use [check.py](../check.py) and [crosscheck.py](../crosscheck.py) as described in the [repository instructions](../README.md). The trial values above explain how the parameters were chosen. The paper proves the bounds analytically.
