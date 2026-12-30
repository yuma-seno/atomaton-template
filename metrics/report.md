# Agent metrics

Read from the sessions stored on this branch. Nothing here is recorded specially: every number is something the agents already wrote down while working.

Generated 2026-12-30.

A session appears in a dated window only if it recorded when its runs ended. Sessions from before run recording existed are counted under All time alone, so the dated windows are thinner than the project was — that gap closes as new sessions arrive, not by anything changing here.

## Runs

| window | runs | gave up | median seconds | longest | median round trips | median seconds each |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Last 7 days | 3 | 0% | 117 | 194 | 16 | 7.3 |
| Last 30 days | 27 | 0% | 23 | 391 | 5 | 4.3 |
| Last year | 37 | 2.7% | 45 | 3,201 | 7 | 5.4 |
| All time | 37 | 2.7% | 45 | 3,201 | 7 | 5.4 |

**Gave up** is every ending that is not `completed` — a ceiling reached, a person asking, a provider hanging up, a loop cut short. Each one is a mechanism deciding the run should not continue, which is worth watching whether or not it was right.

What is left over is not the same as work delivered. `completed` is the core saying its own loop ended rather than being stopped — it says nothing about whether the run produced a report. **Ran to an end without a report**, in each window below, is that question asked separately.

| ended because | runs |
| --- | ---: |
| `completed` | 36 |
| `stopped` | 1 |

## Last 7 days

3 sessions.

**Ran to an end without a report:** 0 of 3 sessions whose last run the core recorded as `completed` — 0%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**375,111 tokens** over 1 run that reported them, **98.5% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**85.3% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 375,111 | 375,111 | 375,111 | 375,111 | 375,111 |
| messages per session | 44 | 77 | 77 | 77 | 153 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 2 | 66.7% |
| `engineer` | 1 | 33.3% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 30 | 0 | 0 | 0% |
| `bash` | 8 | 0 | 0 | 0% |
| `fetch` | 6 | 0 | 0 | 0% |
| `grep` | 6 | 0 | 0 | 0% |
| `search_issues` | 4 | 0 | 0 | 0% |
| `get_issue_comments` | 3 | 0 | 0 | 0% |
| `check_merge_readiness` | 2 | 0 | 0 | 0% |
| `get_check_runs` | 2 | 0 | 0 | 0% |
| `get_pr` | 2 | 0 | 0 | 0% |
| `commit_and_push` | 1 | 0 | 0 | 0% |
| `delegate` | 1 | 0 | 0 | 0% |
| `get_pr_diff` | 1 | 0 | 0 | 0% |
| `glob` | 1 | 0 | 0 | 0% |
| `list_prs` | 1 | 0 | 0 | 0% |
| `load_skill` | 1 | 0 | 0 | 0% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 6 | 75% |
| `edit` | 2 | 25% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 1 | 100% |

## Last 30 days

23 sessions.

**Ran to an end without a report:** 3 of 23 sessions whose last run the core recorded as `completed` — 13%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**7,092,487 tokens** over 17 runs that reported them, **98.1% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**89.3% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 218,757 | 1,297,961 | 1,490,172 | 1,490,172 | 7,092,487 |
| messages per session | 19 | 61 | 84 | 84 | 684 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 11 | 47.8% |
| `atomaton` | 6 | 26.1% |
| `engineer` | 5 | 21.7% |
| `architect` | 1 | 4.3% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 89 | 0 | 0 | 0% |
| `grep` | 50 | 0 | 0 | 0% |
| `bash` | 42 | 1 | 2 | 2.4% |
| `list` | 19 | 0 | 0 | 0% |
| `fetch` | 17 | 1 | 0 | 5.9% |
| `check_merge_readiness` | 11 | 0 | 0 | 0% |
| `get_pr` | 11 | 0 | 0 | 0% |
| `get_issue_comments` | 9 | 0 | 0 | 0% |
| `commit_and_push` | 8 | 0 | 0 | 0% |
| `get_check_runs` | 7 | 0 | 0 | 0% |
| `get_pr_diff` | 6 | 0 | 0 | 0% |
| `get_issue` | 5 | 0 | 0 | 0% |
| `load_skill` | 5 | 0 | 0 | 0% |
| `create_pr` | 4 | 1 | 0 | 25% |
| `get_pr_reviews` | 4 | 0 | 0 | 0% |
| `glob` | 4 | 0 | 0 | 0% |
| `list_pr_review_comments` | 4 | 0 | 0 | 0% |
| `request_close_issue` | 4 | 0 | 0 | 0% |
| `search_issues` | 4 | 0 | 0 | 0% |
| `edit` | 3 | 0 | 0 | 0% |
| `get_branch` | 3 | 0 | 0 | 0% |
| `list_prs` | 3 | 0 | 0 | 0% |
| `merge_pr` | 3 | 0 | 0 | 0% |
| `delegate_readonly` | 2 | 0 | 0 | 0% |
| `delegate` | 1 | 0 | 0 | 0% |
| `sync_branch` | 1 | 1 | 0 | 100% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 36 | 85.7% |
| `edit` | 5 | 11.9% |
| `search` | 1 | 2.4% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 4 | 80% |
| `web-search` | 1 | 20% |

## Last year

29 sessions.

**Ran to an end without a report:** 3 of 28 sessions whose last run the core recorded as `completed` — 10.7%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**11,764,710 tokens** over 23 runs that reported them, **98.1% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**87.7% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 353,028 | 1,237,490 | 1,490,172 | 1,490,172 | 11,764,710 |
| messages per session | 32 | 77 | 99 | 99 | 1,076 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 14 | 48.3% |
| `atomaton` | 9 | 31% |
| `engineer` | 5 | 17.2% |
| `architect` | 1 | 3.4% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 144 | 0 | 0 | 0% |
| `bash` | 92 | 5 | 8 | 5.4% |
| `grep` | 79 | 0 | 0 | 0% |
| `fetch` | 34 | 2 | 0 | 5.9% |
| `list` | 31 | 0 | 0 | 0% |
| `get_pr` | 16 | 0 | 0 | 0% |
| `check_merge_readiness` | 15 | 0 | 0 | 0% |
| `commit_and_push` | 14 | 1 | 0 | 7.1% |
| `get_issue_comments` | 14 | 0 | 0 | 0% |
| `get_check_runs` | 10 | 0 | 0 | 0% |
| `load_skill` | 9 | 0 | 0 | 0% |
| `edit` | 8 | 0 | 0 | 0% |
| `get_pr_diff` | 7 | 0 | 0 | 0% |
| `get_pr_reviews` | 7 | 0 | 0 | 0% |
| `create_pr` | 6 | 1 | 0 | 16.7% |
| `glob` | 6 | 0 | 0 | 0% |
| `get_branch` | 5 | 0 | 0 | 0% |
| `get_issue` | 5 | 0 | 0 | 0% |
| `list_pr_review_comments` | 5 | 0 | 0 | 0% |
| `request_close_issue` | 5 | 0 | 0 | 0% |
| `list_prs` | 4 | 0 | 0 | 0% |
| `search_issues` | 4 | 0 | 0 | 0% |
| `delegate_readonly` | 3 | 0 | 0 | 0% |
| `merge_pr` | 3 | 0 | 0 | 0% |
| `write` | 2 | 0 | 0 | 0% |
| `attach_file` | 1 | 1 | 0 | 100% |
| `create_root_issue` | 1 | 0 | 0 | 0% |
| `delegate` | 1 | 0 | 0 | 0% |
| `list_issues` | 1 | 0 | 0 | 0% |
| `search_code` | 1 | 0 | 0 | 0% |
| `search_remote_code` | 1 | 1 | 0 | 100% |
| `sync_branch` | 1 | 1 | 0 | 100% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 69 | 75% |
| `search` | 8 | 8.7% |
| `edit` | 7 | 7.6% |
| `open` | 4 | 4.3% |
| `verify` | 4 | 4.3% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 8 | 88.9% |
| `web-search` | 1 | 11.1% |

## All time

32 sessions.

**Ran to an end without a report:** 3 of 28 sessions whose last run the core recorded as `completed` — 10.7%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

Neither figure covers 3 sessions with no run record at all — without one, neither question can be asked. Everything from before atoma recorded its runs is in there.

**11,764,710 tokens** over 23 runs that reported them, **98.1% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**87.7% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 353,028 | 1,237,490 | 1,490,172 | 1,490,172 | 11,764,710 |
| messages per session | 24 | 67 | 99 | 99 | 1,091 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 17 | 53.1% |
| `atomaton` | 9 | 28.1% |
| `engineer` | 5 | 15.6% |
| `architect` | 1 | 3.1% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 144 | 0 | 0 | 0% |
| `bash` | 92 | 5 | 8 | 5.4% |
| `grep` | 79 | 0 | 0 | 0% |
| `fetch` | 34 | 2 | 0 | 5.9% |
| `list` | 31 | 0 | 0 | 0% |
| `get_pr` | 16 | 0 | 0 | 0% |
| `check_merge_readiness` | 15 | 0 | 0 | 0% |
| `commit_and_push` | 14 | 1 | 0 | 7.1% |
| `get_issue_comments` | 14 | 0 | 0 | 0% |
| `get_check_runs` | 10 | 0 | 0 | 0% |
| `load_skill` | 9 | 0 | 0 | 0% |
| `edit` | 8 | 0 | 0 | 0% |
| `get_pr_diff` | 7 | 0 | 0 | 0% |
| `get_pr_reviews` | 7 | 0 | 0 | 0% |
| `create_pr` | 6 | 1 | 0 | 16.7% |
| `glob` | 6 | 0 | 0 | 0% |
| `get_branch` | 5 | 0 | 0 | 0% |
| `get_issue` | 5 | 0 | 0 | 0% |
| `list_pr_review_comments` | 5 | 0 | 0 | 0% |
| `request_close_issue` | 5 | 0 | 0 | 0% |
| `list_prs` | 4 | 0 | 0 | 0% |
| `search_issues` | 4 | 0 | 0 | 0% |
| `delegate_readonly` | 3 | 0 | 0 | 0% |
| `merge_pr` | 3 | 0 | 0 | 0% |
| `write` | 2 | 0 | 0 | 0% |
| `attach_file` | 1 | 1 | 0 | 100% |
| `create_root_issue` | 1 | 0 | 0 | 0% |
| `delegate` | 1 | 0 | 0 | 0% |
| `list_issues` | 1 | 0 | 0 | 0% |
| `search_code` | 1 | 0 | 0 | 0% |
| `search_remote_code` | 1 | 1 | 0 | 100% |
| `sync_branch` | 1 | 1 | 0 | 100% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 69 | 75% |
| `search` | 8 | 8.7% |
| `edit` | 7 | 7.6% |
| `open` | 4 | 4.3% |
| `verify` | 4 | 4.3% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 8 | 88.9% |
| `web-search` | 1 | 11.1% |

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

## GitHub API calls

### By MCP tool, all records

No tool call was recorded.

### Last hour, all runs

| workflow | endpoint | calls |
| --- | --- | --- |
| **Atomaton Validate PR** | (all) | 113 |
| Atomaton Validate PR | `api repos/:repo/issues/:n/comments` | 21 |
| Atomaton Validate PR | `release download` | 15 |
| Atomaton Validate PR | `pr view` | 13 |
| Atomaton Validate PR | `run list` | 8 |
| Atomaton Validate PR | `api repos/:repo/commits/9a4866d24357e29f9d27dac750efb9f32bdb577b/check-runs` | 7 |
| Atomaton Validate PR | `api repos/:repo/issues/:n` | 7 |
| Atomaton Validate PR | `api repos/:repo/rules/branches/main` | 5 |
| Atomaton Validate PR | `issue list` | 5 |
| Atomaton Validate PR | `api repos/:repo/actions/runs/:n` | 4 |
| Atomaton Validate PR | `api repos/:repo/commits/4468bac26f8e10c599c746112e45d052a9fc68a4/check-runs` | 4 |
| Atomaton Validate PR | `api repos/:repo/actions/runs/:n/jobs` | 3 |
| Atomaton Validate PR | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 3 |
| Atomaton Validate PR | `api repos/:repo/check-runs/:n` | 3 |
| Atomaton Validate PR | `api repos/:repo/compare/39fc5f75b8cb0a1fa083e7e64bc39ff3541f9850...9a4866d24357e29f9d27dac750efb9f32bdb577b` | 3 |
| Atomaton Validate PR | `workflow run` | 3 |
| Atomaton Validate PR | `api repos/:repo/check-runs` | 2 |
| Atomaton Validate PR | `api repos/:repo/commits/9a4866d24357e29f9d27dac750efb9f32bdb577b/statuses` | 2 |
| Atomaton Validate PR | `api repos/:repo/compare/39fc5f75b8cb0a1fa083e7e64bc39ff3541f9850...4468bac26f8e10c599c746112e45d052a9fc68a4` | 2 |
| Atomaton Validate PR | `workflow view` | 2 |
| Atomaton Validate PR | `api repos/:repo/commits/4468bac26f8e10c599c746112e45d052a9fc68a4/statuses` | 1 |
| **Atomaton Patrol** | (all) | 34 |
| Atomaton Patrol | `api rate_limit` | 11 |
| Atomaton Patrol | `api graphql` | 5 |
| Atomaton Patrol | `api repos/:repo/actions/artifacts` | 4 |
| Atomaton Patrol | `api repos/:repo/issues` | 4 |
| Atomaton Patrol | `api repos/:repo/actions/artifacts/:n/zip` | 3 |
| Atomaton Patrol | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 2 |
| Atomaton Patrol | `api repos/:repo/issues/comments` | 2 |
| Atomaton Patrol | `issue list` | 2 |
| Atomaton Patrol | `api repos/:repo/actions/runs` | 1 |

Total: 147 calls.

### By hour

| hour (UTC) | runs | calls | 304 | by workflow |
| --- | --- | --- | --- | --- |
| 2026-12-30 13:00 | 3 | 45 | 0 | Atomaton Patrol: 43, Atomaton New Release: 2 |
| 2026-12-30 14:00 | 3 | 46 | 0 | Atomaton Patrol: 44, Atomaton New Release: 2 |
| 2026-12-30 15:00 | 3 | 46 | 0 | Atomaton Patrol: 44, Atomaton New Release: 2 |
| 2026-12-30 16:00 | 3 | 47 | 0 | Atomaton Patrol: 45, Atomaton New Release: 2 |
| 2026-12-30 17:00 | 3 | 45 | 0 | Atomaton Patrol: 43, Atomaton New Release: 2 |
| 2026-12-30 18:00 | 6 | 122 | 21 | Atomaton Patrol: 9, Atomaton Validate PR: 113 |

### Quotas by hour

Lowest `remaining` / `limit` GitHub returned in the hour. Jobs read it now and then, not after every call, so the real low can be lower. `unknown`: not read in that hour. A quota is shared by everything that uses its token, so figures of two repositories are not to be added.

| hour (UTC) | github.token core | github.token graphql | github.token search | github.token code_search | ATOMATON_UPDATE_TOKEN core | ATOMATON_UPDATE_TOKEN graphql |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-30 13:00 | 4936 / 5000 | 4991 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2026-12-30 14:00 | 4992 / 5000 | 4996 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2026-12-30 15:00 | 4992 / 5000 | 4999 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2026-12-30 16:00 | 4987 / 5000 | 4997 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2026-12-30 17:00 | 4991 / 5000 | 4998 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2026-12-30 18:00 | 4997 / 5000 | 4998 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |

### By run (latest 20)

| run | workflow / job | endpoint | calls | 304 | core.used Δ | graphql.used Δ |
| --- | --- | --- | --- | --- | --- | --- |
| **52756284859#1** |  |  | 2 | 0 |  |  |
| 52756284859 | Atomaton New Release / notify | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 52756284859 | Atomaton New Release / notify | `issue list` | 1 |  |  |  |
| **52760363367#1** |  |  | 25 | 0 | 4 | 5 |
| 52760363367 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 52760363367 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 52760363367 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 52760363367 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 52760363367 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 52760363367 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 52760363367 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 52760363367 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 2 |  |  |  |
| 52760363367 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 52760363367 | Atomaton Patrol / dashboard | `api graphql` | 5 |  |  |  |
| 52760363367 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **52765396288#1** |  |  | 19 | 0 | 3 | 3 |
| 52765396288 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 52765396288 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 52765396288 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 52765396288 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 52765396288 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 52765396288 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 52765396288 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 1 |  |  |  |
| 52765396288 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 52765396288 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| 52765396288 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| **52766497833#1** |  |  | 2 | 0 |  |  |
| 52766497833 | Atomaton New Release / notify | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 52766497833 | Atomaton New Release / notify | `issue list` | 1 |  |  |  |
| **52770527667#1** |  |  | 25 | 0 | 4 | 2 |
| 52770527667 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 52770527667 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 52770527667 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 52770527667 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 52770527667 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 52770527667 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 52770527667 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 52770527667 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 2 |  |  |  |
| 52770527667 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 52770527667 | Atomaton Patrol / dashboard | `api graphql` | 5 |  |  |  |
| 52770527667 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **52775978268#1** |  |  | 19 | 0 | 6 | 0 |
| 52775978268 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 52775978268 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 52775978268 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 52775978268 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 52775978268 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 52775978268 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 52775978268 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 1 |  |  |  |
| 52775978268 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 52775978268 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 52775978268 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **52776887453#1** |  |  | 2 | 0 |  |  |
| 52776887453 | Atomaton New Release / notify | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 52776887453 | Atomaton New Release / notify | `issue list` | 1 |  |  |  |
| **52781409445#1** |  |  | 25 | 0 | 4 | 1 |
| 52781409445 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 52781409445 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 52781409445 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 52781409445 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 2 |  |  |  |
| 52781409445 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 52781409445 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 52781409445 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 52781409445 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 52781409445 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 52781409445 | Atomaton Patrol / dashboard | `api graphql` | 5 |  |  |  |
| 52781409445 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **52786817857#1** |  |  | 19 | 0 | 3 | 0 |
| 52786817857 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 52786817857 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 52786817857 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 52786817857 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 1 |  |  |  |
| 52786817857 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 52786817857 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 52786817857 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 52786817857 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 52786817857 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 52786817857 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **52787996746#1** |  |  | 2 | 0 |  |  |
| 52787996746 | Atomaton New Release / notify | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 52787996746 | Atomaton New Release / notify | `issue list` | 1 |  |  |  |
| **52792238994#1** |  |  | 26 | 0 | 5 | 2 |
| 52792238994 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 52792238994 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 52792238994 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 52792238994 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 52792238994 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 52792238994 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 3 |  |  |  |
| 52792238994 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 52792238994 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 52792238994 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 52792238994 | Atomaton Patrol / dashboard | `api graphql` | 5 |  |  |  |
| 52792238994 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **52797695269#1** |  |  | 18 | 0 | 4 | 0 |
| 52797695269 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 52797695269 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 52797695269 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 52797695269 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 52797695269 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 52797695269 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 52797695269 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 52797695269 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 52797695269 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **52798611115#1** |  |  | 2 | 0 |  |  |
| 52798611115 | Atomaton New Release / notify | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 52798611115 | Atomaton New Release / notify | `issue list` | 1 |  |  |  |
| **52803122742#1** |  |  | 25 | 0 | 8 | 2 |
| 52803122742 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 52803122742 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 52803122742 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 52803122742 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 52803122742 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 52803122742 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 52803122742 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 52803122742 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 2 |  |  |  |
| 52803122742 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 52803122742 | Atomaton Patrol / dashboard | `api graphql` | 5 |  |  |  |
| 52803122742 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **52808408850#1** |  |  | 9 | 0 | 3 | 0 |
| 52808408850 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 52808408850 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 52808408850 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 52808408850 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 1 |  |  |  |
| 52808408850 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 52808408850 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **52809720748#1** |  |  | 14 | 1 |  |  |
| 52809720748 | Atomaton Validate PR / validate | `release download` | 3 |  |  |  |
| 52809720748 | Atomaton Validate PR / validate | `api repos/:repo/commits/4468bac26f8e10c599c746112e45d052a9fc68a4/check-runs` | 2 |  |  |  |
| 52809720748 | Atomaton Validate PR / validate | `pr view` | 2 |  |  |  |
| 52809720748 | Atomaton Validate PR / validate | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 1 |  |  |  |
| 52809720748 | Atomaton Validate PR / validate | `api repos/:repo/check-runs` | 1 |  |  |  |
| 52809720748 | Atomaton Validate PR / validate | `api repos/:repo/compare/39fc5f75b8cb0a1fa083e7e64bc39ff3541f9850...4468bac26f8e10c599c746112e45d052a9fc68a4` | 1 |  |  |  |
| 52809720748 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 52809720748 | Atomaton Validate PR / validate | `issue list` | 1 |  |  |  |
| 52809720748 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
| 52809720748 | Atomaton Validate PR / validate | `workflow view` | 1 |  |  |  |
| **52810131881#1** |  |  | 28 | 7 |  |  |
| 52810131881 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n/comments` | 9 |  |  |  |
| 52810131881 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n` | 3 |  |  |  |
| 52810131881 | Atomaton Validate PR / validate | `pr view` | 3 |  |  |  |
| 52810131881 | Atomaton Validate PR / validate | `release download` | 3 |  |  |  |
| 52810131881 | Atomaton Validate PR / validate | `api repos/:repo/commits/4468bac26f8e10c599c746112e45d052a9fc68a4/check-runs` | 2 |  |  |  |
| 52810131881 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n` | 1 |  |  |  |
| 52810131881 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n/jobs` | 1 |  |  |  |
| 52810131881 | Atomaton Validate PR / validate | `api repos/:repo/check-runs/:n` | 1 |  |  |  |
| 52810131881 | Atomaton Validate PR / validate | `api repos/:repo/commits/4468bac26f8e10c599c746112e45d052a9fc68a4/statuses` | 1 |  |  |  |
| 52810131881 | Atomaton Validate PR / validate | `api repos/:repo/compare/39fc5f75b8cb0a1fa083e7e64bc39ff3541f9850...4468bac26f8e10c599c746112e45d052a9fc68a4` | 1 |  |  |  |
| 52810131881 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 52810131881 | Atomaton Validate PR / validate | `issue list` | 1 |  |  |  |
| 52810131881 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
| **52810887204#1** |  |  | 14 | 1 |  |  |
| 52810887204 | Atomaton Validate PR / validate | `release download` | 3 |  |  |  |
| 52810887204 | Atomaton Validate PR / validate | `api repos/:repo/commits/9a4866d24357e29f9d27dac750efb9f32bdb577b/check-runs` | 2 |  |  |  |
| 52810887204 | Atomaton Validate PR / validate | `pr view` | 2 |  |  |  |
| 52810887204 | Atomaton Validate PR / validate | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 1 |  |  |  |
| 52810887204 | Atomaton Validate PR / validate | `api repos/:repo/check-runs` | 1 |  |  |  |
| 52810887204 | Atomaton Validate PR / validate | `api repos/:repo/compare/39fc5f75b8cb0a1fa083e7e64bc39ff3541f9850...9a4866d24357e29f9d27dac750efb9f32bdb577b` | 1 |  |  |  |
| 52810887204 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 52810887204 | Atomaton Validate PR / validate | `issue list` | 1 |  |  |  |
| 52810887204 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
| 52810887204 | Atomaton Validate PR / validate | `workflow view` | 1 |  |  |  |
| **52811198240#1** |  |  | 30 | 6 |  |  |
| 52811198240 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n/comments` | 6 |  |  |  |
| 52811198240 | Atomaton Validate PR / validate | `run list` | 4 |  |  |  |
| 52811198240 | Atomaton Validate PR / validate | `api repos/:repo/commits/9a4866d24357e29f9d27dac750efb9f32bdb577b/check-runs` | 3 |  |  |  |
| 52811198240 | Atomaton Validate PR / validate | `pr view` | 3 |  |  |  |
| 52811198240 | Atomaton Validate PR / validate | `release download` | 3 |  |  |  |
| 52811198240 | Atomaton Validate PR / validate | `api repos/:repo/check-runs/:n` | 2 |  |  |  |
| 52811198240 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n` | 2 |  |  |  |
| 52811198240 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n` | 1 |  |  |  |
| 52811198240 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n/jobs` | 1 |  |  |  |
| 52811198240 | Atomaton Validate PR / validate | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 1 |  |  |  |
| 52811198240 | Atomaton Validate PR / validate | `api repos/:repo/commits/9a4866d24357e29f9d27dac750efb9f32bdb577b/statuses` | 1 |  |  |  |
| 52811198240 | Atomaton Validate PR / validate | `api repos/:repo/compare/39fc5f75b8cb0a1fa083e7e64bc39ff3541f9850...9a4866d24357e29f9d27dac750efb9f32bdb577b` | 1 |  |  |  |
| 52811198240 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 52811198240 | Atomaton Validate PR / validate | `issue list` | 1 |  |  |  |
| **52811380582#1** |  |  | 27 | 6 |  |  |
| 52811380582 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n/comments` | 6 |  |  |  |
| 52811380582 | Atomaton Validate PR / validate | `run list` | 4 |  |  |  |
| 52811380582 | Atomaton Validate PR / validate | `pr view` | 3 |  |  |  |
| 52811380582 | Atomaton Validate PR / validate | `release download` | 3 |  |  |  |
| 52811380582 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n` | 2 |  |  |  |
| 52811380582 | Atomaton Validate PR / validate | `api repos/:repo/commits/9a4866d24357e29f9d27dac750efb9f32bdb577b/check-runs` | 2 |  |  |  |
| 52811380582 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n` | 2 |  |  |  |
| 52811380582 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n/jobs` | 1 |  |  |  |
| 52811380582 | Atomaton Validate PR / validate | `api repos/:repo/commits/9a4866d24357e29f9d27dac750efb9f32bdb577b/statuses` | 1 |  |  |  |
| 52811380582 | Atomaton Validate PR / validate | `api repos/:repo/compare/39fc5f75b8cb0a1fa083e7e64bc39ff3541f9850...9a4866d24357e29f9d27dac750efb9f32bdb577b` | 1 |  |  |  |
| 52811380582 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 52811380582 | Atomaton Validate PR / validate | `issue list` | 1 |  |  |  |
