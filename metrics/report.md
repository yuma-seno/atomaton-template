# Agent metrics

Read from the sessions stored on this branch. Nothing here is recorded specially: every number is something the agents already wrote down while working.

Generated 2026-12-24.

A session appears in a dated window only if it recorded when its runs ended. Sessions from before run recording existed are counted under All time alone, so the dated windows are thinner than the project was — that gap closes as new sessions arrive, not by anything changing here.

## Runs

| window | runs | gave up | median seconds | longest | median round trips | median seconds each |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Last 7 days | 10 | 0% | 21 | 45 | 4 | 3.0 |
| Last 30 days | 35 | 2.9% | 30 | 3,201 | 7 | 5.3 |
| Last year | 35 | 2.9% | 30 | 3,201 | 7 | 5.3 |
| All time | 35 | 2.9% | 30 | 3,201 | 7 | 5.3 |

**Gave up** is every ending that is not `completed` — a ceiling reached, a person asking, a provider hanging up, a loop cut short. Each one is a mechanism deciding the run should not continue, which is worth watching whether or not it was right.

What is left over is not the same as work delivered. `completed` is the core saying its own loop ended rather than being stopped — it says nothing about whether the run produced a report. **Ran to an end without a report**, in each window below, is that question asked separately.

| ended because | runs |
| --- | ---: |
| `completed` | 34 |
| `stopped` | 1 |

## Last 7 days

8 sessions.

**Ran to an end without a report:** 3 of 8 sessions whose last run the core recorded as `completed` — 37.5%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**450,282 tokens** over 4 runs that reported them, **99.2% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**71.9% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 104,481 | 162,349 | 162,349 | 162,349 | 450,282 |
| messages per session | 18 | 32 | 32 | 32 | 129 |

| agent | sessions | share |
| --- | ---: | ---: |
| `atomaton` | 4 | 50% |
| `reviewer` | 3 | 37.5% |
| `architect` | 1 | 12.5% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 7 | 0 | 0 | 0% |
| `grep` | 5 | 0 | 0 | 0% |
| `check_merge_readiness` | 3 | 0 | 0 | 0% |
| `fetch` | 3 | 0 | 0 | 0% |
| `glob` | 3 | 0 | 0 | 0% |
| `list` | 3 | 0 | 0 | 0% |
| `request_close_issue` | 3 | 0 | 0 | 0% |
| `commit_and_push` | 2 | 0 | 0 | 0% |
| `create_pr` | 2 | 0 | 0 | 0% |
| `edit` | 2 | 0 | 0 | 0% |
| `load_skill` | 2 | 0 | 0 | 0% |
| `merge_pr` | 2 | 0 | 0 | 0% |
| `bash` | 1 | 0 | 0 | 0% |
| `get_check_runs` | 1 | 0 | 0 | 0% |
| `get_pr` | 1 | 0 | 0 | 0% |
| `get_pr_diff` | 1 | 0 | 0 | 0% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 1 | 100% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 2 | 100% |

## Last 30 days

27 sessions.

**Ran to an end without a report:** 3 of 26 sessions whose last run the core recorded as `completed` — 11.5%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**11,389,599 tokens** over 22 runs that reported them, **98.1% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**87.8% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 353,028 | 1,237,490 | 1,490,172 | 1,490,172 | 11,389,599 |
| messages per session | 24 | 67 | 99 | 99 | 955 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 13 | 48.1% |
| `atomaton` | 9 | 33.3% |
| `engineer` | 4 | 14.8% |
| `architect` | 1 | 3.7% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 114 | 0 | 0 | 0% |
| `bash` | 84 | 5 | 8 | 6% |
| `grep` | 77 | 0 | 0 | 0% |
| `fetch` | 31 | 2 | 0 | 6.5% |
| `list` | 31 | 0 | 0 | 0% |
| `get_pr` | 15 | 0 | 0 | 0% |
| `check_merge_readiness` | 14 | 0 | 0 | 0% |
| `commit_and_push` | 13 | 1 | 0 | 7.7% |
| `get_issue_comments` | 11 | 0 | 0 | 0% |
| `get_check_runs` | 9 | 0 | 0 | 0% |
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
| `delegate_readonly` | 3 | 0 | 0 | 0% |
| `list_prs` | 3 | 0 | 0 | 0% |
| `merge_pr` | 3 | 0 | 0 | 0% |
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
| `other` | 63 | 75% |
| `search` | 8 | 9.5% |
| `edit` | 5 | 6% |
| `open` | 4 | 4.8% |
| `verify` | 4 | 4.8% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 8 | 88.9% |
| `web-search` | 1 | 11.1% |

## Last year

27 sessions.

**Ran to an end without a report:** 3 of 26 sessions whose last run the core recorded as `completed` — 11.5%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**11,389,599 tokens** over 22 runs that reported them, **98.1% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**87.8% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 353,028 | 1,237,490 | 1,490,172 | 1,490,172 | 11,389,599 |
| messages per session | 24 | 67 | 99 | 99 | 955 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 13 | 48.1% |
| `atomaton` | 9 | 33.3% |
| `engineer` | 4 | 14.8% |
| `architect` | 1 | 3.7% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 114 | 0 | 0 | 0% |
| `bash` | 84 | 5 | 8 | 6% |
| `grep` | 77 | 0 | 0 | 0% |
| `fetch` | 31 | 2 | 0 | 6.5% |
| `list` | 31 | 0 | 0 | 0% |
| `get_pr` | 15 | 0 | 0 | 0% |
| `check_merge_readiness` | 14 | 0 | 0 | 0% |
| `commit_and_push` | 13 | 1 | 0 | 7.7% |
| `get_issue_comments` | 11 | 0 | 0 | 0% |
| `get_check_runs` | 9 | 0 | 0 | 0% |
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
| `delegate_readonly` | 3 | 0 | 0 | 0% |
| `list_prs` | 3 | 0 | 0 | 0% |
| `merge_pr` | 3 | 0 | 0 | 0% |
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
| `other` | 63 | 75% |
| `search` | 8 | 9.5% |
| `edit` | 5 | 6% |
| `open` | 4 | 4.8% |
| `verify` | 4 | 4.8% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 8 | 88.9% |
| `web-search` | 1 | 11.1% |

## All time

27 sessions.

**Ran to an end without a report:** 3 of 26 sessions whose last run the core recorded as `completed` — 11.5%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**11,389,599 tokens** over 22 runs that reported them, **98.1% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**87.8% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 353,028 | 1,237,490 | 1,490,172 | 1,490,172 | 11,389,599 |
| messages per session | 24 | 67 | 99 | 99 | 955 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 13 | 48.1% |
| `atomaton` | 9 | 33.3% |
| `engineer` | 4 | 14.8% |
| `architect` | 1 | 3.7% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 114 | 0 | 0 | 0% |
| `bash` | 84 | 5 | 8 | 6% |
| `grep` | 77 | 0 | 0 | 0% |
| `fetch` | 31 | 2 | 0 | 6.5% |
| `list` | 31 | 0 | 0 | 0% |
| `get_pr` | 15 | 0 | 0 | 0% |
| `check_merge_readiness` | 14 | 0 | 0 | 0% |
| `commit_and_push` | 13 | 1 | 0 | 7.7% |
| `get_issue_comments` | 11 | 0 | 0 | 0% |
| `get_check_runs` | 9 | 0 | 0 | 0% |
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
| `delegate_readonly` | 3 | 0 | 0 | 0% |
| `list_prs` | 3 | 0 | 0 | 0% |
| `merge_pr` | 3 | 0 | 0 | 0% |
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
| `other` | 63 | 75% |
| `search` | 8 | 9.5% |
| `edit` | 5 | 6% |
| `open` | 4 | 4.8% |
| `verify` | 4 | 4.8% |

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

### Last hour, all runs

| workflow | endpoint | calls |
| --- | --- | --- |
| **Atomaton Validate PR** | (all) | 169 |
| Atomaton Validate PR | `pr view` | 33 |
| Atomaton Validate PR | `api repos/:repo/issues/:n/comments` | 15 |
| Atomaton Validate PR | `release download` | 15 |
| Atomaton Validate PR | `api repos/:repo/rules/branches/main` | 13 |
| Atomaton Validate PR | `api repos/:repo/issues/:n` | 12 |
| Atomaton Validate PR | `api repos/:repo/commits/e0b635420ce9b6e99edfbc2ed6452fb845d4b9b4/check-runs` | 7 |
| Atomaton Validate PR | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 6 |
| Atomaton Validate PR | `api repos/:repo/commits/2c31f07706cae7dbe6f4fdee57b912cfdbb17030/check-runs` | 5 |
| Atomaton Validate PR | `api repos/:repo/commits/478a8f00ec6daebef311c21aa2dbc317dbb5ba46/check-runs` | 5 |
| Atomaton Validate PR | `api repos/:repo/commits/50e74c086c9bdfd0b825c27c5c3002b288402d73/check-runs` | 5 |
| Atomaton Validate PR | `api repos/:repo/compare/8a208b9eb15bbb9a3e436465f4d4c07cc8b0308e...e0b635420ce9b6e99edfbc2ed6452fb845d4b9b4` | 5 |
| Atomaton Validate PR | `workflow run` | 5 |
| Atomaton Validate PR | `api repos/:repo/actions/runs/:n` | 4 |
| Atomaton Validate PR | `api repos/:repo/actions/runs/:n/jobs` | 4 |
| Atomaton Validate PR | `api repos/:repo/check-runs` | 4 |
| Atomaton Validate PR | `api repos/:repo/check-runs/:n` | 4 |
| Atomaton Validate PR | `api repos/:repo/compare/8a208b9eb15bbb9a3e436465f4d4c07cc8b0308e...2c31f07706cae7dbe6f4fdee57b912cfdbb17030` | 4 |
| Atomaton Validate PR | `api repos/:repo/compare/8a208b9eb15bbb9a3e436465f4d4c07cc8b0308e...478a8f00ec6daebef311c21aa2dbc317dbb5ba46` | 4 |
| Atomaton Validate PR | `workflow view` | 4 |
| Atomaton Validate PR | `issue comment` | 3 |
| Atomaton Validate PR | `api repos/:repo/commits/478a8f00ec6daebef311c21aa2dbc317dbb5ba46/statuses` | 2 |
| Atomaton Validate PR | `api repos/:repo/issues/:n/labels` | 2 |
| Atomaton Validate PR | `issue list` | 2 |
| Atomaton Validate PR | `label create` | 2 |
| Atomaton Validate PR | `api repos/:repo/actions/runs` | 1 |
| Atomaton Validate PR | `api repos/:repo/compare/main...478a8f00ec6daebef311c21aa2dbc317dbb5ba46` | 1 |
| Atomaton Validate PR | `api repos/:repo/pulls/:n/files` | 1 |
| Atomaton Validate PR | `pr merge` | 1 |
| **Atomaton Patrol** | (all) | 88 |
| Atomaton Patrol | `api repos/:repo/actions/artifacts/:n/zip` | 42 |
| Atomaton Patrol | `api rate_limit` | 11 |
| Atomaton Patrol | `api graphql` | 5 |
| Atomaton Patrol | `run list` | 5 |
| Atomaton Patrol | `api repos/:repo/actions/artifacts` | 4 |
| Atomaton Patrol | `api repos/:repo/issues` | 4 |
| Atomaton Patrol | `api repos/:repo/issues/:n/comments` | 4 |
| Atomaton Patrol | `api repos/:repo/issues/:n` | 3 |
| Atomaton Patrol | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 2 |
| Atomaton Patrol | `api repos/:repo/issues/comments` | 2 |
| Atomaton Patrol | `issue list` | 2 |
| Atomaton Patrol | `api repos/:repo/actions/runs` | 1 |
| Atomaton Patrol | `api repos/:repo/commits/50e74c086c9bdfd0b825c27c5c3002b288402d73/check-runs` | 1 |
| Atomaton Patrol | `api repos/:repo/issues/:n/labels/atomaton%2Fwaiting-for-person` | 1 |
| Atomaton Patrol | `pr view` | 1 |
| **Atomaton Check** | (all) | 25 |
| Atomaton Check | `api repos/:repo/commits/:sha/branches-where-head` | 4 |
| Atomaton Check | `api repos/:repo/pulls/:n/files` | 4 |
| Atomaton Check | `pr view` | 4 |
| Atomaton Check | `run list` | 4 |
| Atomaton Check | `workflow run` | 4 |
| Atomaton Check | `api repos/:repo/actions/runs/:n/jobs` | 1 |
| Atomaton Check | `api repos/:repo/commits/2c31f07706cae7dbe6f4fdee57b912cfdbb17030/check-runs` | 1 |
| Atomaton Check | `api repos/:repo/commits/478a8f00ec6daebef311c21aa2dbc317dbb5ba46/check-runs` | 1 |
| Atomaton Check | `api repos/:repo/commits/50e74c086c9bdfd0b825c27c5c3002b288402d73/check-runs` | 1 |
| Atomaton Check | `api repos/:repo/commits/e0b635420ce9b6e99edfbc2ed6452fb845d4b9b4/check-runs` | 1 |
| **Atomaton Update** | (all) | 15 |
| Atomaton Update | `pr list` | 2 |
| Atomaton Update | `release download` | 2 |
| Atomaton Update | `api repos/:repo` | 1 |
| Atomaton Update | `api repos/:repo/contents/.github/workflows/atomaton-pr-entry.yml` | 1 |
| Atomaton Update | `api repos/:repo/issues/:n/comments` | 1 |
| Atomaton Update | `api repos/:repo/pulls/:n/files` | 1 |
| Atomaton Update | `api repos/:repo/releases/latest` | 1 |
| Atomaton Update | `api repos/:repo/statuses/478a8f00ec6daebef311c21aa2dbc317dbb5ba46` | 1 |
| Atomaton Update | `issue list` | 1 |
| Atomaton Update | `pr create` | 1 |
| Atomaton Update | `pr view` | 1 |
| Atomaton Update | `run list` | 1 |
| Atomaton Update | `workflow run` | 1 |
| **Atomaton PR Entry** | (all) | 14 |
| Atomaton PR Entry | `api repos/:repo/pulls/:n/files` | 3 |
| Atomaton PR Entry | `pr view` | 3 |
| Atomaton PR Entry | `run list` | 3 |
| Atomaton PR Entry | `workflow run` | 3 |
| Atomaton PR Entry | `api repos/:repo/actions/runs/:n/jobs` | 2 |
| **Atomaton Manual Comment** | (all) | 13 |
| Atomaton Manual Comment | `run list` | 5 |
| Atomaton Manual Comment | `api repos/:repo/issues/:n/comments` | 2 |
| Atomaton Manual Comment | `api repos/:repo/collaborators/yuma-seno/permission` | 1 |
| Atomaton Manual Comment | `api repos/:repo/issues/:n` | 1 |
| Atomaton Manual Comment | `api repos/:repo/issues/comments/:n` | 1 |
| Atomaton Manual Comment | `api repos/:repo/pulls/:n/files` | 1 |
| Atomaton Manual Comment | `pr view` | 1 |
| Atomaton Manual Comment | `workflow run` | 1 |
| **Atomaton PR Closed** | (all) | 7 |
| Atomaton PR Closed | `api repos/:repo/issues/:n/comments` | 2 |
| Atomaton PR Closed | `pr view` | 2 |
| Atomaton PR Closed | `api repos/:repo/commits/478a8f00ec6daebef311c21aa2dbc317dbb5ba46/check-runs` | 1 |
| Atomaton PR Closed | `api repos/:repo/issues/:n` | 1 |
| Atomaton PR Closed | `api repos/:repo/rules/branches/main` | 1 |
| **Atomaton New Release** | (all) | 3 |
| Atomaton New Release | `api repos/:repo/releases/latest` | 1 |
| Atomaton New Release | `pr list` | 1 |
| Atomaton New Release | `workflow run` | 1 |
| **Atomaton Deploy Entry** | (all) | 0 |

Total: 334 calls.

### By hour

| hour (UTC) | runs | calls | 304 | by workflow |
| --- | --- | --- | --- | --- |
| 2026-12-24 05:00 | 10 | 143 | 4 | Atomaton Patrol: 55, Atomaton Validate PR: 52, Atomaton PR Closed: 7, Atomaton Update: 18, Atomaton Deploy Entry: 0, Atomaton Check: 8, Atomaton New Release: 3 |
| 2026-12-24 06:00 | 3 | 44 | 0 | Atomaton Patrol: 42, Atomaton New Release: 2 |
| 2026-12-24 07:00 | 10 | 124 | 4 | Atomaton Patrol: 43, Atomaton New Release: 2, Atomaton Validate PR: 57, Atomaton PR Closed: 9, Atomaton Check: 7, Atomaton PR Entry: 6, Atomaton Deploy Entry: 0 |
| 2026-12-24 08:00 | 3 | 58 | 0 | Atomaton Patrol: 56, Atomaton New Release: 2 |
| 2026-12-24 09:00 | 15 | 179 | 8 | Atomaton Patrol: 54, Atomaton Validate PR: 80, Atomaton PR Closed: 7, Atomaton Check: 14, Atomaton New Release: 3, Atomaton Deploy Entry: 0, Atomaton Update: 17, Atomaton PR Entry: 4 |
| 2026-12-24 10:00 | 22 | 296 | 23 | Atomaton Patrol: 88, Atomaton Validate PR: 142, Atomaton PR Closed: 7, Atomaton Check: 18, Atomaton Deploy Entry: 0, Atomaton PR Entry: 10, Atomaton New Release: 3, Atomaton Update: 15, Atomaton Manual Comment: 13 |

### By run (latest 20)

| run | workflow / job | endpoint | calls | 304 | core.used Δ | graphql.used Δ |
| --- | --- | --- | --- | --- | --- | --- |
| **51562283476#1** |  |  | 0 | 0 |  |  |
| **51562204376#1** |  |  | 15 | 0 |  |  |
| 51562204376 | Atomaton Update / update | `pr list` | 2 |  |  |  |
| 51562204376 | Atomaton Update / update | `release download` | 2 |  |  |  |
| 51562204376 | Atomaton Update / update | `api repos/:repo` | 1 |  |  |  |
| 51562204376 | Atomaton Update / update | `api repos/:repo/contents/.github/workflows/atomaton-pr-entry.yml` | 1 |  |  |  |
| 51562204376 | Atomaton Update / update | `api repos/:repo/issues/:n/comments` | 1 |  |  |  |
| 51562204376 | Atomaton Update / update | `api repos/:repo/pulls/:n/files` | 1 |  |  |  |
| 51562204376 | Atomaton Update / update | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 51562204376 | Atomaton Update / update | `api repos/:repo/statuses/478a8f00ec6daebef311c21aa2dbc317dbb5ba46` | 1 |  |  |  |
| 51562204376 | Atomaton Update / update | `issue list` | 1 |  |  |  |
| 51562204376 | Atomaton Update / update | `pr create` | 1 |  |  |  |
| 51562204376 | Atomaton Update / update | `pr view` | 1 |  |  |  |
| 51562204376 | Atomaton Update / update | `run list` | 1 |  |  |  |
| 51562204376 | Atomaton Update / update | `workflow run` | 1 |  |  |  |
| **51562297463#1** |  |  | 18 | 1 |  |  |
| 51562297463 | Atomaton Validate PR / machinery | `release download` | 2 |  |  |  |
| 51562297463 | Atomaton Validate PR / machinery | `api repos/:repo/compare/8a208b9eb15bbb9a3e436465f4d4c07cc8b0308e...478a8f00ec6daebef311c21aa2dbc317dbb5ba46` | 1 |  |  |  |
| 51562297463 | Atomaton Validate PR / machinery | `pr view` | 1 |  |  |  |
| 51562297463 | Atomaton Validate PR / validate | `release download` | 3 |  |  |  |
| 51562297463 | Atomaton Validate PR / validate | `api repos/:repo/commits/478a8f00ec6daebef311c21aa2dbc317dbb5ba46/check-runs` | 2 |  |  |  |
| 51562297463 | Atomaton Validate PR / validate | `pr view` | 2 |  |  |  |
| 51562297463 | Atomaton Validate PR / validate | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 1 |  |  |  |
| 51562297463 | Atomaton Validate PR / validate | `api repos/:repo/check-runs` | 1 |  |  |  |
| 51562297463 | Atomaton Validate PR / validate | `api repos/:repo/compare/8a208b9eb15bbb9a3e436465f4d4c07cc8b0308e...478a8f00ec6daebef311c21aa2dbc317dbb5ba46` | 1 |  |  |  |
| 51562297463 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 51562297463 | Atomaton Validate PR / validate | `issue list` | 1 |  |  |  |
| 51562297463 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
| 51562297463 | Atomaton Validate PR / validate | `workflow view` | 1 |  |  |  |
| **51562504023#1** |  |  | 6 | 0 |  |  |
| 51562504023 | Atomaton Check / atomaton-check | `api repos/:repo/commits/:sha/branches-where-head` | 1 |  |  |  |
| 51562504023 | Atomaton Check / signal-validation | `api repos/:repo/commits/478a8f00ec6daebef311c21aa2dbc317dbb5ba46/check-runs` | 1 |  |  |  |
| 51562504023 | Atomaton Check / signal-validation | `api repos/:repo/pulls/:n/files` | 1 |  |  |  |
| 51562504023 | Atomaton Check / signal-validation | `pr view` | 1 |  |  |  |
| 51562504023 | Atomaton Check / signal-validation | `run list` | 1 |  |  |  |
| 51562504023 | Atomaton Check / signal-validation | `workflow run` | 1 |  |  |  |
| **51562733201#1** |  |  | 35 | 3 |  |  |
| 51562733201 | Atomaton Validate PR / machinery | `release download` | 2 |  |  |  |
| 51562733201 | Atomaton Validate PR / machinery | `api repos/:repo/compare/8a208b9eb15bbb9a3e436465f4d4c07cc8b0308e...478a8f00ec6daebef311c21aa2dbc317dbb5ba46` | 1 |  |  |  |
| 51562733201 | Atomaton Validate PR / machinery | `pr view` | 1 |  |  |  |
| 51562733201 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n/comments` | 3 |  |  |  |
| 51562733201 | Atomaton Validate PR / validate | `pr view` | 3 |  |  |  |
| 51562733201 | Atomaton Validate PR / validate | `release download` | 3 |  |  |  |
| 51562733201 | Atomaton Validate PR / validate | `api repos/:repo/commits/478a8f00ec6daebef311c21aa2dbc317dbb5ba46/check-runs` | 2 |  |  |  |
| 51562733201 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n` | 1 |  |  |  |
| 51562733201 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n/jobs` | 1 |  |  |  |
| 51562733201 | Atomaton Validate PR / validate | `api repos/:repo/check-runs/:n` | 1 |  |  |  |
| 51562733201 | Atomaton Validate PR / validate | `api repos/:repo/commits/478a8f00ec6daebef311c21aa2dbc317dbb5ba46/statuses` | 1 |  |  |  |
| 51562733201 | Atomaton Validate PR / validate | `api repos/:repo/compare/8a208b9eb15bbb9a3e436465f4d4c07cc8b0308e...478a8f00ec6daebef311c21aa2dbc317dbb5ba46` | 1 |  |  |  |
| 51562733201 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n` | 1 |  |  |  |
| 51562733201 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 51562733201 | Atomaton Validate PR / validate | `issue list` | 1 |  |  |  |
| 51562733201 | Atomaton Validate PR / auto-merge | `pr view` | 3 |  |  |  |
| 51562733201 | Atomaton Validate PR / auto-merge | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 51562733201 | Atomaton Validate PR / auto-merge | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 1 |  |  |  |
| 51562733201 | Atomaton Validate PR / auto-merge | `api repos/:repo/commits/478a8f00ec6daebef311c21aa2dbc317dbb5ba46/check-runs` | 1 |  |  |  |
| 51562733201 | Atomaton Validate PR / auto-merge | `api repos/:repo/commits/478a8f00ec6daebef311c21aa2dbc317dbb5ba46/statuses` | 1 |  |  |  |
| 51562733201 | Atomaton Validate PR / auto-merge | `api repos/:repo/compare/main...478a8f00ec6daebef311c21aa2dbc317dbb5ba46` | 1 |  |  |  |
| 51562733201 | Atomaton Validate PR / auto-merge | `api repos/:repo/issues/:n/comments` | 1 |  |  |  |
| 51562733201 | Atomaton Validate PR / auto-merge | `api repos/:repo/pulls/:n/files` | 1 |  |  |  |
| 51562733201 | Atomaton Validate PR / auto-merge | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 51562733201 | Atomaton Validate PR / auto-merge | `pr merge` | 1 |  |  |  |
| **51563031380#1** |  |  | 7 | 0 |  |  |
| 51563031380 | Atomaton PR Closed / stop-run | `api repos/:repo/issues/:n/comments` | 1 |  |  |  |
| 51563031380 | Atomaton PR Closed / strip-turn-labels | `api repos/:repo/commits/478a8f00ec6daebef311c21aa2dbc317dbb5ba46/check-runs` | 1 |  |  |  |
| 51563031380 | Atomaton PR Closed / strip-turn-labels | `api repos/:repo/issues/:n` | 1 |  |  |  |
| 51563031380 | Atomaton PR Closed / strip-turn-labels | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 51563031380 | Atomaton PR Closed / strip-turn-labels | `pr view` | 1 |  |  |  |
| 51563031380 | Atomaton PR Closed / reinvoke-origin-agent | `api repos/:repo/issues/:n/comments` | 1 |  |  |  |
| 51563031380 | Atomaton PR Closed / reinvoke-origin-agent | `pr view` | 1 |  |  |  |
| **51563031679#1** |  |  | 0 | 0 |  |  |
| **51563236246#1** |  |  | 0 | 0 |  |  |
| **51563240757#1** |  |  | 5 | 0 |  |  |
| 51563240757 | Atomaton PR Entry / hand-off | `api repos/:repo/actions/runs/:n/jobs` | 1 |  |  |  |
| 51563240757 | Atomaton PR Entry / hand-off | `api repos/:repo/pulls/:n/files` | 1 |  |  |  |
| 51563240757 | Atomaton PR Entry / hand-off | `pr view` | 1 |  |  |  |
| 51563240757 | Atomaton PR Entry / hand-off | `run list` | 1 |  |  |  |
| 51563240757 | Atomaton PR Entry / hand-off | `workflow run` | 1 |  |  |  |
| **51563371797#1** |  |  | 14 | 1 |  |  |
| 51563371797 | Atomaton Validate PR / machinery | `api repos/:repo/compare/8a208b9eb15bbb9a3e436465f4d4c07cc8b0308e...2c31f07706cae7dbe6f4fdee57b912cfdbb17030` | 1 |  |  |  |
| 51563371797 | Atomaton Validate PR / machinery | `pr view` | 1 |  |  |  |
| 51563371797 | Atomaton Validate PR / validate | `api repos/:repo/commits/2c31f07706cae7dbe6f4fdee57b912cfdbb17030/check-runs` | 2 |  |  |  |
| 51563371797 | Atomaton Validate PR / validate | `pr view` | 2 |  |  |  |
| 51563371797 | Atomaton Validate PR / validate | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 1 |  |  |  |
| 51563371797 | Atomaton Validate PR / validate | `api repos/:repo/check-runs` | 1 |  |  |  |
| 51563371797 | Atomaton Validate PR / validate | `api repos/:repo/compare/8a208b9eb15bbb9a3e436465f4d4c07cc8b0308e...2c31f07706cae7dbe6f4fdee57b912cfdbb17030` | 1 |  |  |  |
| 51563371797 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 51563371797 | Atomaton Validate PR / validate | `issue comment` | 1 |  |  |  |
| 51563371797 | Atomaton Validate PR / validate | `release download` | 1 |  |  |  |
| 51563371797 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
| 51563371797 | Atomaton Validate PR / validate | `workflow view` | 1 |  |  |  |
| **51563589748#1** |  |  | 6 | 0 |  |  |
| 51563589748 | Atomaton Check / atomaton-check | `api repos/:repo/commits/:sha/branches-where-head` | 1 |  |  |  |
| 51563589748 | Atomaton Check / signal-validation | `api repos/:repo/commits/2c31f07706cae7dbe6f4fdee57b912cfdbb17030/check-runs` | 1 |  |  |  |
| 51563589748 | Atomaton Check / signal-validation | `api repos/:repo/pulls/:n/files` | 1 |  |  |  |
| 51563589748 | Atomaton Check / signal-validation | `pr view` | 1 |  |  |  |
| 51563589748 | Atomaton Check / signal-validation | `run list` | 1 |  |  |  |
| 51563589748 | Atomaton Check / signal-validation | `workflow run` | 1 |  |  |  |
| **51563986538#1** |  |  | 23 | 3 |  |  |
| 51563986538 | Atomaton Validate PR / machinery | `api repos/:repo/compare/8a208b9eb15bbb9a3e436465f4d4c07cc8b0308e...2c31f07706cae7dbe6f4fdee57b912cfdbb17030` | 1 |  |  |  |
| 51563986538 | Atomaton Validate PR / machinery | `pr view` | 1 |  |  |  |
| 51563986538 | Atomaton Validate PR / validate | `pr view` | 4 |  |  |  |
| 51563986538 | Atomaton Validate PR / validate | `api repos/:repo/commits/2c31f07706cae7dbe6f4fdee57b912cfdbb17030/check-runs` | 3 |  |  |  |
| 51563986538 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n` | 3 |  |  |  |
| 51563986538 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n/comments` | 2 |  |  |  |
| 51563986538 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 2 |  |  |  |
| 51563986538 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n` | 1 |  |  |  |
| 51563986538 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n/jobs` | 1 |  |  |  |
| 51563986538 | Atomaton Validate PR / validate | `api repos/:repo/check-runs/:n` | 1 |  |  |  |
| 51563986538 | Atomaton Validate PR / validate | `api repos/:repo/compare/8a208b9eb15bbb9a3e436465f4d4c07cc8b0308e...2c31f07706cae7dbe6f4fdee57b912cfdbb17030` | 1 |  |  |  |
| 51563986538 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n/labels` | 1 |  |  |  |
| 51563986538 | Atomaton Validate PR / validate | `label create` | 1 |  |  |  |
| 51563986538 | Atomaton Validate PR / validate | `release download` | 1 |  |  |  |
| **51564678071#1** |  |  | 0 | 0 |  |  |
| **51564681515#1** |  |  | 5 | 0 |  |  |
| 51564681515 | Atomaton PR Entry / hand-off | `api repos/:repo/actions/runs/:n/jobs` | 1 |  |  |  |
| 51564681515 | Atomaton PR Entry / hand-off | `api repos/:repo/pulls/:n/files` | 1 |  |  |  |
| 51564681515 | Atomaton PR Entry / hand-off | `pr view` | 1 |  |  |  |
| 51564681515 | Atomaton PR Entry / hand-off | `run list` | 1 |  |  |  |
| 51564681515 | Atomaton PR Entry / hand-off | `workflow run` | 1 |  |  |  |
| **51564737674#1** |  |  | 14 | 1 |  |  |
| 51564737674 | Atomaton Validate PR / machinery | `api repos/:repo/compare/8a208b9eb15bbb9a3e436465f4d4c07cc8b0308e...e0b635420ce9b6e99edfbc2ed6452fb845d4b9b4` | 1 |  |  |  |
| 51564737674 | Atomaton Validate PR / machinery | `pr view` | 1 |  |  |  |
| 51564737674 | Atomaton Validate PR / validate | `api repos/:repo/commits/e0b635420ce9b6e99edfbc2ed6452fb845d4b9b4/check-runs` | 2 |  |  |  |
| 51564737674 | Atomaton Validate PR / validate | `pr view` | 2 |  |  |  |
| 51564737674 | Atomaton Validate PR / validate | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 1 |  |  |  |
| 51564737674 | Atomaton Validate PR / validate | `api repos/:repo/check-runs` | 1 |  |  |  |
| 51564737674 | Atomaton Validate PR / validate | `api repos/:repo/compare/8a208b9eb15bbb9a3e436465f4d4c07cc8b0308e...e0b635420ce9b6e99edfbc2ed6452fb845d4b9b4` | 1 |  |  |  |
| 51564737674 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 51564737674 | Atomaton Validate PR / validate | `issue comment` | 1 |  |  |  |
| 51564737674 | Atomaton Validate PR / validate | `release download` | 1 |  |  |  |
| 51564737674 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
| 51564737674 | Atomaton Validate PR / validate | `workflow view` | 1 |  |  |  |
| **51564934437#1** |  |  | 6 | 0 |  |  |
| 51564934437 | Atomaton Check / atomaton-check | `api repos/:repo/commits/:sha/branches-where-head` | 1 |  |  |  |
| 51564934437 | Atomaton Check / signal-validation | `api repos/:repo/commits/e0b635420ce9b6e99edfbc2ed6452fb845d4b9b4/check-runs` | 1 |  |  |  |
| 51564934437 | Atomaton Check / signal-validation | `api repos/:repo/pulls/:n/files` | 1 |  |  |  |
| 51564934437 | Atomaton Check / signal-validation | `pr view` | 1 |  |  |  |
| 51564934437 | Atomaton Check / signal-validation | `run list` | 1 |  |  |  |
| 51564934437 | Atomaton Check / signal-validation | `workflow run` | 1 |  |  |  |
| **51565335392#1** |  |  | 20 | 3 |  |  |
| 51565335392 | Atomaton Validate PR / machinery | `api repos/:repo/compare/8a208b9eb15bbb9a3e436465f4d4c07cc8b0308e...e0b635420ce9b6e99edfbc2ed6452fb845d4b9b4` | 1 |  |  |  |
| 51565335392 | Atomaton Validate PR / machinery | `pr view` | 1 |  |  |  |
| 51565335392 | Atomaton Validate PR / validate | `pr view` | 4 |  |  |  |
| 51565335392 | Atomaton Validate PR / validate | `api repos/:repo/commits/e0b635420ce9b6e99edfbc2ed6452fb845d4b9b4/check-runs` | 3 |  |  |  |
| 51565335392 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n` | 2 |  |  |  |
| 51565335392 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n/comments` | 2 |  |  |  |
| 51565335392 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 2 |  |  |  |
| 51565335392 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n` | 1 |  |  |  |
| 51565335392 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n/jobs` | 1 |  |  |  |
| 51565335392 | Atomaton Validate PR / validate | `api repos/:repo/check-runs/:n` | 1 |  |  |  |
| 51565335392 | Atomaton Validate PR / validate | `api repos/:repo/compare/8a208b9eb15bbb9a3e436465f4d4c07cc8b0308e...e0b635420ce9b6e99edfbc2ed6452fb845d4b9b4` | 1 |  |  |  |
| 51565335392 | Atomaton Validate PR / validate | `release download` | 1 |  |  |  |
| **51566303628#1** |  |  | 40 | 0 | 35 | 0 |
| 51566303628 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 51566303628 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 32 |  |  |  |
| 51566303628 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 51566303628 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 51566303628 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 51566303628 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **51566839462#1** |  |  | 13 | 1 |  |  |
| 51566839462 | Atomaton Manual Comment / parse | `run list` | 5 |  |  |  |
| 51566839462 | Atomaton Manual Comment / parse | `api repos/:repo/issues/:n/comments` | 2 |  |  |  |
| 51566839462 | Atomaton Manual Comment / parse | `api repos/:repo/collaborators/yuma-seno/permission` | 1 |  |  |  |
| 51566839462 | Atomaton Manual Comment / parse | `api repos/:repo/issues/:n` | 1 |  |  |  |
| 51566839462 | Atomaton Manual Comment / parse | `api repos/:repo/issues/comments/:n` | 1 |  |  |  |
| 51566839462 | Atomaton Manual Comment / parse | `api repos/:repo/pulls/:n/files` | 1 |  |  |  |
| 51566839462 | Atomaton Manual Comment / parse | `pr view` | 1 |  |  |  |
| 51566839462 | Atomaton Manual Comment / parse | `workflow run` | 1 |  |  |  |
| **51566901052#1** |  |  | 18 | 6 |  |  |
| 51566901052 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n/comments` | 5 |  |  |  |
| 51566901052 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n` | 3 |  |  |  |
| 51566901052 | Atomaton Validate PR / validate | `pr view` | 3 |  |  |  |
| 51566901052 | Atomaton Validate PR / validate | `api repos/:repo/commits/e0b635420ce9b6e99edfbc2ed6452fb845d4b9b4/check-runs` | 2 |  |  |  |
| 51566901052 | Atomaton Validate PR / validate | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 1 |  |  |  |
| 51566901052 | Atomaton Validate PR / validate | `api repos/:repo/compare/8a208b9eb15bbb9a3e436465f4d4c07cc8b0308e...e0b635420ce9b6e99edfbc2ed6452fb845d4b9b4` | 1 |  |  |  |
| 51566901052 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 51566901052 | Atomaton Validate PR / validate | `release download` | 1 |  |  |  |
| 51566901052 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
