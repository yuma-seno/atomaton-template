# Agent metrics

Read from the sessions stored on this branch. Nothing here is recorded specially: every number is something the agents already wrote down while working.

Generated 2026-12-17.

A session appears in a dated window only if it recorded when its runs ended. Sessions from before run recording existed are counted under All time alone, so the dated windows are thinner than the project was — that gap closes as new sessions arrive, not by anything changing here.

## Runs

| window | runs | gave up | median seconds | longest | median round trips | median seconds each |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Last 7 days | 8 | 0% | 17 | 289 | 6 | 4.3 |
| Last 30 days | 23 | 4.3% | 75 | 3,201 | 10 | 13.0 |
| Last year | 23 | 4.3% | 75 | 3,201 | 10 | 13.0 |
| All time | 23 | 4.3% | 75 | 3,201 | 10 | 13.0 |

**Gave up** is every ending that is not `completed` — a ceiling reached, a person asking, a provider hanging up, a loop cut short. Each one is a mechanism deciding the run should not continue, which is worth watching whether or not it was right.

What is left over is not the same as work delivered. `completed` is the core saying its own loop ended rather than being stopped — it says nothing about whether the run produced a report. **Ran to an end without a report**, in each window below, is that question asked separately.

| ended because | runs |
| --- | ---: |
| `completed` | 22 |
| `stopped` | 1 |

## Last 7 days

7 sessions.

**Ran to an end without a report:** 0 of 7 sessions whose last run the core recorded as `completed` — 0%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**3,048,428 tokens** over 7 runs that reported them, **98.8% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**88.7% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 235,781 | 1,297,961 | 1,297,961 | 1,297,961 | 3,048,428 |
| messages per session | 17 | 61 | 61 | 61 | 180 |

| agent | sessions | share |
| --- | ---: | ---: |
| `engineer` | 3 | 42.9% |
| `reviewer` | 3 | 42.9% |
| `atomaton` | 1 | 14.3% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `bash` | 30 | 1 | 2 | 3.3% |
| `grep` | 13 | 0 | 0 | 0% |
| `read` | 12 | 0 | 0 | 0% |
| `get_issue` | 4 | 0 | 0 | 0% |
| `get_pr` | 4 | 0 | 0 | 0% |
| `check_merge_readiness` | 3 | 0 | 0 | 0% |
| `commit_and_push` | 3 | 0 | 0 | 0% |
| `get_issue_comments` | 2 | 0 | 0 | 0% |
| `get_branch` | 1 | 0 | 0 | 0% |
| `get_check_runs` | 1 | 0 | 0 | 0% |
| `get_pr_diff` | 1 | 0 | 0 | 0% |
| `get_pr_reviews` | 1 | 0 | 0 | 0% |
| `list_pr_review_comments` | 1 | 0 | 0 | 0% |
| `sync_branch` | 1 | 1 | 0 | 100% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 27 | 90% |
| `edit` | 2 | 6.7% |
| `search` | 1 | 3.3% |

No skill recorded.

## Last 30 days

17 sessions.

**Ran to an end without a report:** 0 of 16 sessions whose last run the core recorded as `completed` — 0%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**10,743,806 tokens** over 16 runs that reported them, **98% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**88.5% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 601,828 | 1,297,961 | 1,490,172 | 1,490,172 | 10,743,806 |
| messages per session | 46 | 84 | 99 | 99 | 800 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 9 | 52.9% |
| `atomaton` | 5 | 29.4% |
| `engineer` | 3 | 17.6% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 107 | 0 | 0 | 0% |
| `bash` | 81 | 5 | 8 | 6.2% |
| `grep` | 71 | 0 | 0 | 0% |
| `fetch` | 28 | 2 | 0 | 7.1% |
| `list` | 28 | 0 | 0 | 0% |
| `get_pr` | 14 | 0 | 0 | 0% |
| `get_issue_comments` | 11 | 0 | 0 | 0% |
| `check_merge_readiness` | 10 | 0 | 0 | 0% |
| `commit_and_push` | 10 | 1 | 0 | 10% |
| `get_check_runs` | 8 | 0 | 0 | 0% |
| `get_pr_reviews` | 7 | 0 | 0 | 0% |
| `load_skill` | 7 | 0 | 0 | 0% |
| `edit` | 6 | 0 | 0 | 0% |
| `get_pr_diff` | 6 | 0 | 0 | 0% |
| `get_branch` | 5 | 0 | 0 | 0% |
| `get_issue` | 5 | 0 | 0 | 0% |
| `list_pr_review_comments` | 5 | 0 | 0 | 0% |
| `create_pr` | 4 | 1 | 0 | 25% |
| `delegate_readonly` | 3 | 0 | 0 | 0% |
| `glob` | 3 | 0 | 0 | 0% |
| `list_prs` | 3 | 0 | 0 | 0% |
| `request_close_issue` | 2 | 0 | 0 | 0% |
| `write` | 2 | 0 | 0 | 0% |
| `attach_file` | 1 | 1 | 0 | 100% |
| `create_root_issue` | 1 | 0 | 0 | 0% |
| `list_issues` | 1 | 0 | 0 | 0% |
| `merge_pr` | 1 | 0 | 0 | 0% |
| `search_code` | 1 | 0 | 0 | 0% |
| `search_remote_code` | 1 | 1 | 0 | 100% |
| `sync_branch` | 1 | 1 | 0 | 100% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 61 | 75.3% |
| `search` | 8 | 9.9% |
| `edit` | 4 | 4.9% |
| `open` | 4 | 4.9% |
| `verify` | 4 | 4.9% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 6 | 85.7% |
| `web-search` | 1 | 14.3% |

## Last year

17 sessions.

**Ran to an end without a report:** 0 of 16 sessions whose last run the core recorded as `completed` — 0%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**10,743,806 tokens** over 16 runs that reported them, **98% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**88.5% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 601,828 | 1,297,961 | 1,490,172 | 1,490,172 | 10,743,806 |
| messages per session | 46 | 84 | 99 | 99 | 800 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 9 | 52.9% |
| `atomaton` | 5 | 29.4% |
| `engineer` | 3 | 17.6% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 107 | 0 | 0 | 0% |
| `bash` | 81 | 5 | 8 | 6.2% |
| `grep` | 71 | 0 | 0 | 0% |
| `fetch` | 28 | 2 | 0 | 7.1% |
| `list` | 28 | 0 | 0 | 0% |
| `get_pr` | 14 | 0 | 0 | 0% |
| `get_issue_comments` | 11 | 0 | 0 | 0% |
| `check_merge_readiness` | 10 | 0 | 0 | 0% |
| `commit_and_push` | 10 | 1 | 0 | 10% |
| `get_check_runs` | 8 | 0 | 0 | 0% |
| `get_pr_reviews` | 7 | 0 | 0 | 0% |
| `load_skill` | 7 | 0 | 0 | 0% |
| `edit` | 6 | 0 | 0 | 0% |
| `get_pr_diff` | 6 | 0 | 0 | 0% |
| `get_branch` | 5 | 0 | 0 | 0% |
| `get_issue` | 5 | 0 | 0 | 0% |
| `list_pr_review_comments` | 5 | 0 | 0 | 0% |
| `create_pr` | 4 | 1 | 0 | 25% |
| `delegate_readonly` | 3 | 0 | 0 | 0% |
| `glob` | 3 | 0 | 0 | 0% |
| `list_prs` | 3 | 0 | 0 | 0% |
| `request_close_issue` | 2 | 0 | 0 | 0% |
| `write` | 2 | 0 | 0 | 0% |
| `attach_file` | 1 | 1 | 0 | 100% |
| `create_root_issue` | 1 | 0 | 0 | 0% |
| `list_issues` | 1 | 0 | 0 | 0% |
| `merge_pr` | 1 | 0 | 0 | 0% |
| `search_code` | 1 | 0 | 0 | 0% |
| `search_remote_code` | 1 | 1 | 0 | 100% |
| `sync_branch` | 1 | 1 | 0 | 100% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 61 | 75.3% |
| `search` | 8 | 9.9% |
| `edit` | 4 | 4.9% |
| `open` | 4 | 4.9% |
| `verify` | 4 | 4.9% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 6 | 85.7% |
| `web-search` | 1 | 14.3% |

## All time

17 sessions.

**Ran to an end without a report:** 0 of 16 sessions whose last run the core recorded as `completed` — 0%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**10,743,806 tokens** over 16 runs that reported them, **98% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**88.5% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 601,828 | 1,297,961 | 1,490,172 | 1,490,172 | 10,743,806 |
| messages per session | 46 | 84 | 99 | 99 | 800 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 9 | 52.9% |
| `atomaton` | 5 | 29.4% |
| `engineer` | 3 | 17.6% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 107 | 0 | 0 | 0% |
| `bash` | 81 | 5 | 8 | 6.2% |
| `grep` | 71 | 0 | 0 | 0% |
| `fetch` | 28 | 2 | 0 | 7.1% |
| `list` | 28 | 0 | 0 | 0% |
| `get_pr` | 14 | 0 | 0 | 0% |
| `get_issue_comments` | 11 | 0 | 0 | 0% |
| `check_merge_readiness` | 10 | 0 | 0 | 0% |
| `commit_and_push` | 10 | 1 | 0 | 10% |
| `get_check_runs` | 8 | 0 | 0 | 0% |
| `get_pr_reviews` | 7 | 0 | 0 | 0% |
| `load_skill` | 7 | 0 | 0 | 0% |
| `edit` | 6 | 0 | 0 | 0% |
| `get_pr_diff` | 6 | 0 | 0 | 0% |
| `get_branch` | 5 | 0 | 0 | 0% |
| `get_issue` | 5 | 0 | 0 | 0% |
| `list_pr_review_comments` | 5 | 0 | 0 | 0% |
| `create_pr` | 4 | 1 | 0 | 25% |
| `delegate_readonly` | 3 | 0 | 0 | 0% |
| `glob` | 3 | 0 | 0 | 0% |
| `list_prs` | 3 | 0 | 0 | 0% |
| `request_close_issue` | 2 | 0 | 0 | 0% |
| `write` | 2 | 0 | 0 | 0% |
| `attach_file` | 1 | 1 | 0 | 100% |
| `create_root_issue` | 1 | 0 | 0 | 0% |
| `list_issues` | 1 | 0 | 0 | 0% |
| `merge_pr` | 1 | 0 | 0 | 0% |
| `search_code` | 1 | 0 | 0 | 0% |
| `search_remote_code` | 1 | 1 | 0 | 100% |
| `sync_branch` | 1 | 1 | 0 | 100% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 61 | 75.3% |
| `search` | 8 | 9.9% |
| `edit` | 4 | 4.9% |
| `open` | 4 | 4.9% |
| `verify` | 4 | 4.9% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 6 | 85.7% |
| `web-search` | 1 | 14.3% |

## Degraded answers

A tool can answer and report that it answered badly — a search that came back unranked, a log that went nowhere. The call succeeded, so it is neither a failure nor a refusal, and it is easy for one of these to run for months with nobody reading it. **Read `last seen` before `reports`**: an old count is a fixed fault. That date is when the session file was last written, which is the run that touched it last and not necessarily the run that reported the problem — so it errs recent.

Nothing reported a problem alongside an answer.

## Never used

Over all time, because something used once a year is still used. Each of these sits in the prompt of every run and returns nothing.

Every declared server has been called at least once.

Skills never loaded:

- `agent-prompt-surface`
- `customer-doc`
- `diagram`
- `environment`
- `explainer-video`
- `gh-actions-surface`
- `invariant-shape`
- `on-demand-audit`
- `pipeline-setup`
- `reference-repos`
- `screenshot`
- `secrets-in-a-check`
- `vector-design`
- `visual-design`
