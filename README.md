# Argus Review Service

Argus is an AI code review service in development. It aims to turn a code diff into a short list of findings that a developer can verify. Each finding should identify the affected line, explain what could go wrong, and point to the evidence behind the claim.

**Current status:** The repository contains the project structure and placeholders for the service, tests, and deployment configuration. The first milestone is a repeatable review of a sample diff. There is no runnable API yet.

## What a review should look like

Consider a change to a function that returns the first few items in a list.

```diff
 def first_items(items, limit):
-    return items[:limit]
+    return items[:limit + 1]
```

A reviewer needs to know whether the extra item is intentional. Argus should check the function's callers and tests before flagging a regression.

**Illustrative finding** assuming an existing test requires an empty result when the limit is zero.

| Field | Example |
| --- | --- |
| Location | `pagination.py`, line 2 |
| Finding | A zero limit now returns one item from a nonempty list. |
| Evidence | The existing test expects `first_items(["A"], 0)` to return `[]`. The new slice evaluates to `["A"]`. |
| Suggested fix | Restore `items[:limit]` if the limit still represents the maximum number of results. |

If the intended behavior is unclear, the review should surface that question and explain what evidence is missing.

## How Argus will review a change

1. **Accept the diff.** Create a review record and return an identifier so the caller can check its status.
2. **Gather context.** Read the changed lines, then inspect relevant source files, callers, and tests.
3. **Investigate possible defects.** Form a hypothesis about the behavior that changed. Choose the next check based on the evidence collected so far.
4. **Challenge each finding.** Look for evidence that contradicts the claim. Remove unsupported findings and combine duplicates.
5. **Return the review.** Save the findings, supporting evidence, and any unresolved questions for retrieval.

The review loop is where the agent makes decisions. For example, it may inspect a caller after reading a diff, search for a boundary test, or stop once it has enough evidence. The service will control which tools are available, when approval is required, and when the review must stop.

## Project structure

The application lives under `src/argus/`. Each directory has a planned responsibility.

| Directory | Responsibility |
| --- | --- |
| `api/`, `worker/` | Accept requests, process queued reviews, and expose results. |
| `domain/` | Define reviews, findings, evidence, and review status. |
| `application/` | Coordinate the review loop and decide which findings qualify for the final report. |
| `perception/`, `memory/` | Select relevant context and track what has already been checked. |
| `reasoning/`, `reflection/` | Investigate possible defects and critique proposed findings. |
| `action/`, `tools/` | Dispatch approved operations to read diffs, inspect files, and search the repository. |
| `collaboration/` | Divide review tasks among reviewers and reconcile their findings. |
| `governance/` | Enforce approval rules and record review activity. |
| `adapters/` | Connect the service to models, repository access, storage, and the job queue. |

## Development roadmap

- [x] Define the package layout and test directories.
- [ ] Add a sample diff, original source, and expected findings under `tests/fixtures/`.
- [ ] Submit a diff and retrieve a stored review using a deterministic test model.
- [ ] Add repository search and file inspection to the review loop.
- [ ] Validate findings against source evidence and test cases.
- [ ] Compare independent reviews and reconcile conflicting conclusions.
- [ ] Enforce approval rules and verify that review decisions can be audited.
- [ ] Run an end-to-end review and publish evaluation results.

## How progress will be measured

The baseline will use a fixed set of diffs with expected findings. It will include changes that introduce defects and changes that are safe. Comparing each implementation against the same cases will show whether additional review steps improve results.

| Measure | Question |
| --- | --- |
| Precision | How many reported findings identify real defects? |
| Recall | How many known defects does Argus catch? |
| Evidence quality | Can a developer verify each claim from the cited code or test? |
| Review time | How long does a review take from submission to completion? |
| Review cost | How many model calls, tokens, and tool calls does each review require? |
