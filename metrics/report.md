# Agent metrics

Read from the sessions stored on this branch. Nothing here is recorded specially: every number is something the agents already wrote down while working.

Generated 2026-12-19.

A session appears in a dated window only if it recorded when its runs ended. Sessions from before run recording existed are counted under All time alone, so the dated windows are thinner than the project was — that gap closes as new sessions arrive, not by anything changing here.

## Runs

| window | runs | gave up | median seconds | longest | median round trips | median seconds each |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Last 7 days | 15 | 0% | 16 | 289 | 4 | 4.1 |
| Last 30 days | 30 | 3.3% | 56 | 3,201 | 7 | 5.4 |
| Last year | 30 | 3.3% | 56 | 3,201 | 7 | 5.4 |
| All time | 30 | 3.3% | 56 | 3,201 | 7 | 5.4 |

**Gave up** is every ending that is not `completed` — a ceiling reached, a person asking, a provider hanging up, a loop cut short. Each one is a mechanism deciding the run should not continue, which is worth watching whether or not it was right.

What is left over is not the same as work delivered. `completed` is the core saying its own loop ended rather than being stopped — it says nothing about whether the run produced a report. **Ran to an end without a report**, in each window below, is that question asked separately.

| ended because | runs |
| --- | ---: |
| `completed` | 29 |
| `stopped` | 1 |

## Last 7 days

13 sessions.

**Ran to an end without a report:** 2 of 13 sessions whose last run the core recorded as `completed` — 15.4%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**3,510,769 tokens** over 11 runs that reported them, **98.8% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**88.1% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 162,349 | 715,087 | 1,297,961 | 1,297,961 | 3,510,769 |
| messages per session | 14 | 44 | 61 | 61 | 271 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 5 | 38.5% |
| `engineer` | 4 | 30.8% |
| `atomaton` | 3 | 23.1% |
| `architect` | 1 | 7.7% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `bash` | 32 | 1 | 2 | 3.1% |
| `read` | 17 | 0 | 0 | 0% |
| `grep` | 15 | 0 | 0 | 0% |
| `commit_and_push` | 6 | 0 | 0 | 0% |
| `check_merge_readiness` | 5 | 0 | 0 | 0% |
| `get_issue` | 4 | 0 | 0 | 0% |
| `get_pr` | 4 | 0 | 0 | 0% |
| `list` | 3 | 0 | 0 | 0% |
| `create_pr` | 2 | 0 | 0 | 0% |
| `edit` | 2 | 0 | 0 | 0% |
| `get_issue_comments` | 2 | 0 | 0 | 0% |
| `glob` | 2 | 0 | 0 | 0% |
| `get_branch` | 1 | 0 | 0 | 0% |
| `get_check_runs` | 1 | 0 | 0 | 0% |
| `get_pr_diff` | 1 | 0 | 0 | 0% |
| `get_pr_reviews` | 1 | 0 | 0 | 0% |
| `list_pr_review_comments` | 1 | 0 | 0 | 0% |
| `load_skill` | 1 | 0 | 0 | 0% |
| `merge_pr` | 1 | 0 | 0 | 0% |
| `request_close_issue` | 1 | 0 | 0 | 0% |
| `sync_branch` | 1 | 1 | 0 | 100% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 28 | 87.5% |
| `edit` | 3 | 9.4% |
| `search` | 1 | 3.1% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 1 | 100% |

## Last 30 days

23 sessions.

**Ran to an end without a report:** 2 of 22 sessions whose last run the core recorded as `completed` — 9.1%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**11,206,147 tokens** over 20 runs that reported them, **98.1% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**88.3% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 384,113 | 1,297,961 | 1,490,172 | 1,490,172 | 11,206,147 |
| messages per session | 41 | 67 | 99 | 99 | 891 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 11 | 47.8% |
| `atomaton` | 7 | 30.4% |
| `engineer` | 4 | 17.4% |
| `architect` | 1 | 4.3% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 112 | 0 | 0 | 0% |
| `bash` | 83 | 5 | 8 | 6% |
| `grep` | 73 | 0 | 0 | 0% |
| `list` | 31 | 0 | 0 | 0% |
| `fetch` | 28 | 2 | 0 | 7.1% |
| `get_pr` | 14 | 0 | 0 | 0% |
| `commit_and_push` | 13 | 1 | 0 | 7.7% |
| `check_merge_readiness` | 12 | 0 | 0 | 0% |
| `get_issue_comments` | 11 | 0 | 0 | 0% |
| `edit` | 8 | 0 | 0 | 0% |
| `get_check_runs` | 8 | 0 | 0 | 0% |
| `load_skill` | 8 | 0 | 0 | 0% |
| `get_pr_reviews` | 7 | 0 | 0 | 0% |
| `create_pr` | 6 | 1 | 0 | 16.7% |
| `get_pr_diff` | 6 | 0 | 0 | 0% |
| `get_branch` | 5 | 0 | 0 | 0% |
| `get_issue` | 5 | 0 | 0 | 0% |
| `glob` | 5 | 0 | 0 | 0% |
| `list_pr_review_comments` | 5 | 0 | 0 | 0% |
| `delegate_readonly` | 3 | 0 | 0 | 0% |
| `list_prs` | 3 | 0 | 0 | 0% |
| `request_close_issue` | 3 | 0 | 0 | 0% |
| `merge_pr` | 2 | 0 | 0 | 0% |
| `write` | 2 | 0 | 0 | 0% |
| `attach_file` | 1 | 1 | 0 | 100% |
| `create_root_issue` | 1 | 0 | 0 | 0% |
| `list_issues` | 1 | 0 | 0 | 0% |
| `search_code` | 1 | 0 | 0 | 0% |
| `search_remote_code` | 1 | 1 | 0 | 100% |
| `sync_branch` | 1 | 1 | 0 | 100% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 62 | 74.7% |
| `search` | 8 | 9.6% |
| `edit` | 5 | 6% |
| `open` | 4 | 4.8% |
| `verify` | 4 | 4.8% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 7 | 87.5% |
| `web-search` | 1 | 12.5% |

## Last year

23 sessions.

**Ran to an end without a report:** 2 of 22 sessions whose last run the core recorded as `completed` — 9.1%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**11,206,147 tokens** over 20 runs that reported them, **98.1% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**88.3% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 384,113 | 1,297,961 | 1,490,172 | 1,490,172 | 11,206,147 |
| messages per session | 41 | 67 | 99 | 99 | 891 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 11 | 47.8% |
| `atomaton` | 7 | 30.4% |
| `engineer` | 4 | 17.4% |
| `architect` | 1 | 4.3% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 112 | 0 | 0 | 0% |
| `bash` | 83 | 5 | 8 | 6% |
| `grep` | 73 | 0 | 0 | 0% |
| `list` | 31 | 0 | 0 | 0% |
| `fetch` | 28 | 2 | 0 | 7.1% |
| `get_pr` | 14 | 0 | 0 | 0% |
| `commit_and_push` | 13 | 1 | 0 | 7.7% |
| `check_merge_readiness` | 12 | 0 | 0 | 0% |
| `get_issue_comments` | 11 | 0 | 0 | 0% |
| `edit` | 8 | 0 | 0 | 0% |
| `get_check_runs` | 8 | 0 | 0 | 0% |
| `load_skill` | 8 | 0 | 0 | 0% |
| `get_pr_reviews` | 7 | 0 | 0 | 0% |
| `create_pr` | 6 | 1 | 0 | 16.7% |
| `get_pr_diff` | 6 | 0 | 0 | 0% |
| `get_branch` | 5 | 0 | 0 | 0% |
| `get_issue` | 5 | 0 | 0 | 0% |
| `glob` | 5 | 0 | 0 | 0% |
| `list_pr_review_comments` | 5 | 0 | 0 | 0% |
| `delegate_readonly` | 3 | 0 | 0 | 0% |
| `list_prs` | 3 | 0 | 0 | 0% |
| `request_close_issue` | 3 | 0 | 0 | 0% |
| `merge_pr` | 2 | 0 | 0 | 0% |
| `write` | 2 | 0 | 0 | 0% |
| `attach_file` | 1 | 1 | 0 | 100% |
| `create_root_issue` | 1 | 0 | 0 | 0% |
| `list_issues` | 1 | 0 | 0 | 0% |
| `search_code` | 1 | 0 | 0 | 0% |
| `search_remote_code` | 1 | 1 | 0 | 100% |
| `sync_branch` | 1 | 1 | 0 | 100% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 62 | 74.7% |
| `search` | 8 | 9.6% |
| `edit` | 5 | 6% |
| `open` | 4 | 4.8% |
| `verify` | 4 | 4.8% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 7 | 87.5% |
| `web-search` | 1 | 12.5% |

## All time

23 sessions.

**Ran to an end without a report:** 2 of 22 sessions whose last run the core recorded as `completed` — 9.1%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**11,206,147 tokens** over 20 runs that reported them, **98.1% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**88.3% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 384,113 | 1,297,961 | 1,490,172 | 1,490,172 | 11,206,147 |
| messages per session | 41 | 67 | 99 | 99 | 891 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 11 | 47.8% |
| `atomaton` | 7 | 30.4% |
| `engineer` | 4 | 17.4% |
| `architect` | 1 | 4.3% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 112 | 0 | 0 | 0% |
| `bash` | 83 | 5 | 8 | 6% |
| `grep` | 73 | 0 | 0 | 0% |
| `list` | 31 | 0 | 0 | 0% |
| `fetch` | 28 | 2 | 0 | 7.1% |
| `get_pr` | 14 | 0 | 0 | 0% |
| `commit_and_push` | 13 | 1 | 0 | 7.7% |
| `check_merge_readiness` | 12 | 0 | 0 | 0% |
| `get_issue_comments` | 11 | 0 | 0 | 0% |
| `edit` | 8 | 0 | 0 | 0% |
| `get_check_runs` | 8 | 0 | 0 | 0% |
| `load_skill` | 8 | 0 | 0 | 0% |
| `get_pr_reviews` | 7 | 0 | 0 | 0% |
| `create_pr` | 6 | 1 | 0 | 16.7% |
| `get_pr_diff` | 6 | 0 | 0 | 0% |
| `get_branch` | 5 | 0 | 0 | 0% |
| `get_issue` | 5 | 0 | 0 | 0% |
| `glob` | 5 | 0 | 0 | 0% |
| `list_pr_review_comments` | 5 | 0 | 0 | 0% |
| `delegate_readonly` | 3 | 0 | 0 | 0% |
| `list_prs` | 3 | 0 | 0 | 0% |
| `request_close_issue` | 3 | 0 | 0 | 0% |
| `merge_pr` | 2 | 0 | 0 | 0% |
| `write` | 2 | 0 | 0 | 0% |
| `attach_file` | 1 | 1 | 0 | 100% |
| `create_root_issue` | 1 | 0 | 0 | 0% |
| `list_issues` | 1 | 0 | 0 | 0% |
| `search_code` | 1 | 0 | 0 | 0% |
| `search_remote_code` | 1 | 1 | 0 | 100% |
| `sync_branch` | 1 | 1 | 0 | 100% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 62 | 74.7% |
| `search` | 8 | 9.6% |
| `edit` | 5 | 6% |
| `open` | 4 | 4.8% |
| `verify` | 4 | 4.8% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 7 | 87.5% |
| `web-search` | 1 | 12.5% |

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
- `object-design`
- `on-demand-audit`
- `pipeline-setup`
- `project-bootstrap`
- `reference-repos`
- `screenshot`
- `secrets-in-a-check`
- `testing`
- `vector-design`
- `visual-design`
