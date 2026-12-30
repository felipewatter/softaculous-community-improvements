# Softaculous community improvements

An independent, offline demonstration for administrators using Softaculous with Control Web Panel. The [review of 30 ideas](REVIEW.md) links to vendor documentation and prior requests. Seven narrower proposals have runnable examples here. This project is unaffiliated with either vendor.

## Try the example

Use Python 3.10 or later with the standard library. Run from this directory.

```sh
python3 diagnostics.py < example.json
python3 -m unittest -v
```

The first command prints JSON. Site 1 shows a PHP mismatch, a listed copy with no restore evidence, and an availability regression. Site 2 is deferred because only 20 minutes and 400 MiB remain after the first job and the reserve. Three incoming events yield two distinct records.

## Reading the results

| Proposal | Inputs and interpretation |
|---|---|
| 24 · PHP | Supply comparable readings for one site. Major and minor versions are compared. Use `null` for missing or proxy-only readings and `"redirect"` for redirected HTTP. Two disagreeing observations still show a mismatch. |
| 25 · Recovery | Supply four flags for the same copy. Use `true` for observed success, `false` for an explicit failure and `null` for unknown or inapplicable. Any failure triggers review. A listing alone cannot establish integrity or recoverability. |
| 26 · Window | Jobs are simulated serially in input order. Each accepted job consumes its estimated duration and retained storage. The reserve stays untouched. Deferred jobs consume nothing. Start offsets are minutes from the window opening. Allow for temporary workspace in the estimates. |
| 27 · Availability | Supply comparable checks before and after a completed update. Only a transition from healthy to unhealthy is a regression. Investigate before deciding on recovery. |
| 28 · Trends | Supply paired duration and size histories, oldest first. A spike means the latest sample reached twice the median of at least three earlier samples. This illustrative threshold is independent of the scheduling estimates. |
| 29 · Updates | Counts are pending updates per site. Totals include only known counts. Missing counts are reported separately for each component. |
| 30 · Events | Use unique numeric event IDs and site aliases. Repeated identical events collapse within one batch. An ID collision with different content or an unknown site invalidates the input. Output is ordered by ID. |

## Scope and data handling

[example.json](example.json) is the complete version 1 input format. Supply every field and use synthetic numeric aliases. Do not submit production exports, logs, access details, domains or client data. Inputs must be UTF-8 JSON up to 2,000,000 bytes. Integers range from 0 to 10¹². Job estimates must be positive. Unsupported fields and duplicate keys are rejected. Exit code 2 indicates invalid input.

The tool accepts manually normalized observations. It makes no network requests and performs no installations, updates, backups, restore tests or outgoing callbacks. The reported evidence depends entirely on the input. A native panel implementation would need a trusted collector and persistent event IDs.

## Feedback

Please reference the proposal number and include only a synthetic example, expected behavior and observed result. Links to existing documentation or forum discussions are welcome.
