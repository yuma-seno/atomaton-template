# Agent metrics

Read from the sessions stored on this branch. Nothing here is recorded specially: every number is something the agents already wrote down while working.

Generated 2026-12-31.

A session appears in a dated window only if it recorded when its runs ended. Sessions from before run recording existed are counted under All time alone, so the dated windows are thinner than the project was — that gap closes as new sessions arrive, not by anything changing here.

## Runs

| window | runs | gave up | median seconds | longest | median round trips | median seconds each |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Last 7 days | 10 | 0% | 45 | 194 | 5 | 9.6 |
| Last 30 days | 34 | 0% | 28 | 391 | 4 | 7.3 |
| Last year | 44 | 2.3% | 40 | 3,201 | 6 | 7.5 |
| All time | 44 | 2.3% | 40 | 3,201 | 6 | 7.5 |

**Gave up** is every ending that is not `completed` — a ceiling reached, a person asking, a provider hanging up, a loop cut short. Each one is a mechanism deciding the run should not continue, which is worth watching whether or not it was right.

What is left over is not the same as work delivered. `completed` is the core saying its own loop ended rather than being stopped — it says nothing about whether the run produced a report. **Ran to an end without a report**, in each window below, is that question asked separately.

| ended because | runs |
| --- | ---: |
| `completed` | 43 |
| `stopped` | 1 |

## Last 7 days

6 sessions.

**Ran to an end without a report:** 2 of 6 sessions whose last run the core recorded as `completed` — 33.3%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**2,745,065 tokens** over 3 runs that reported them, **98.7% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**71.5% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 986,656 | 1,383,298 | 1,383,298 | 1,383,298 | 2,745,065 |
| messages per session | 32 | 77 | 77 | 77 | 229 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 3 | 50% |
| `engineer` | 2 | 33.3% |
| `atomaton` | 1 | 16.7% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 30 | 0 | 0 | 0% |
| `bash` | 12 | 0 | 0 | 0% |
| `fetch` | 6 | 0 | 0 | 0% |
| `grep` | 6 | 0 | 0 | 0% |
| `search_issues` | 4 | 0 | 0 | 0% |
| `check_merge_readiness` | 3 | 0 | 0 | 0% |
| `get_issue_comments` | 3 | 0 | 0 | 0% |
| `get_pr` | 3 | 0 | 0 | 0% |
| `commit_and_push` | 2 | 0 | 0 | 0% |
| `create_pr` | 2 | 0 | 0 | 0% |
| `delegate` | 2 | 0 | 0 | 0% |
| `get_check_runs` | 2 | 0 | 0 | 0% |
| `get_issue` | 2 | 0 | 0 | 0% |
| `launch_sub_agent` | 2 | 0 | 0 | 0% |
| `load_skill` | 2 | 0 | 0 | 0% |
| `create_sub_issue` | 1 | 0 | 0 | 0% |
| `get_issue_family` | 1 | 0 | 0 | 0% |
| `get_pr_diff` | 1 | 0 | 0 | 0% |
| `get_pr_reviews` | 1 | 0 | 0 | 0% |
| `glob` | 1 | 0 | 0 | 0% |
| `list_issues` | 1 | 0 | 0 | 0% |
| `list_prs` | 1 | 0 | 0 | 0% |
| `merge_base_into_branch` | 1 | 0 | 0 | 0% |
| `merge_pr` | 1 | 0 | 0 | 0% |
| `request_close_issue` | 1 | 0 | 0 | 0% |
| `return_to_parent` | 1 | 0 | 0 | 0% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 9 | 75% |
| `edit` | 3 | 25% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 2 | 100% |

## Last 30 days

26 sessions.

**Ran to an end without a report:** 5 of 26 sessions whose last run the core recorded as `completed` — 19.2%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**9,462,441 tokens** over 19 runs that reported them, **98.3% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**84.3% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 235,781 | 1,383,298 | 1,490,172 | 1,490,172 | 9,462,441 |
| messages per session | 21 | 61 | 84 | 84 | 760 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 12 | 46.2% |
| `atomaton` | 7 | 26.9% |
| `engineer` | 6 | 23.1% |
| `architect` | 1 | 3.8% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 89 | 0 | 0 | 0% |
| `grep` | 50 | 0 | 0 | 0% |
| `bash` | 46 | 1 | 2 | 2.2% |
| `list` | 19 | 0 | 0 | 0% |
| `fetch` | 17 | 1 | 0 | 5.9% |
| `check_merge_readiness` | 12 | 0 | 0 | 0% |
| `get_pr` | 12 | 0 | 0 | 0% |
| `commit_and_push` | 9 | 0 | 0 | 0% |
| `get_issue_comments` | 9 | 0 | 0 | 0% |
| `get_check_runs` | 7 | 0 | 0 | 0% |
| `get_issue` | 7 | 0 | 0 | 0% |
| `create_pr` | 6 | 1 | 0 | 16.7% |
| `get_pr_diff` | 6 | 0 | 0 | 0% |
| `load_skill` | 6 | 0 | 0 | 0% |
| `get_pr_reviews` | 5 | 0 | 0 | 0% |
| `request_close_issue` | 5 | 0 | 0 | 0% |
| `glob` | 4 | 0 | 0 | 0% |
| `list_pr_review_comments` | 4 | 0 | 0 | 0% |
| `merge_pr` | 4 | 0 | 0 | 0% |
| `search_issues` | 4 | 0 | 0 | 0% |
| `edit` | 3 | 0 | 0 | 0% |
| `get_branch` | 3 | 0 | 0 | 0% |
| `list_prs` | 3 | 0 | 0 | 0% |
| `delegate` | 2 | 0 | 0 | 0% |
| `delegate_readonly` | 2 | 0 | 0 | 0% |
| `launch_sub_agent` | 2 | 0 | 0 | 0% |
| `create_sub_issue` | 1 | 0 | 0 | 0% |
| `get_issue_family` | 1 | 0 | 0 | 0% |
| `list_issues` | 1 | 0 | 0 | 0% |
| `merge_base_into_branch` | 1 | 0 | 0 | 0% |
| `return_to_parent` | 1 | 0 | 0 | 0% |
| `sync_branch` | 1 | 1 | 0 | 100% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 39 | 84.8% |
| `edit` | 6 | 13% |
| `search` | 1 | 2.2% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 5 | 83.3% |
| `web-search` | 1 | 16.7% |

## Last year

32 sessions.

**Ran to an end without a report:** 5 of 31 sessions whose last run the core recorded as `completed` — 16.1%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**14,134,664 tokens** over 25 runs that reported them, **98.2% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**84.6% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 375,111 | 1,297,961 | 1,490,172 | 1,490,172 | 14,134,664 |
| messages per session | 32 | 67 | 99 | 99 | 1,152 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 15 | 46.9% |
| `atomaton` | 10 | 31.3% |
| `engineer` | 6 | 18.8% |
| `architect` | 1 | 3.1% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 144 | 0 | 0 | 0% |
| `bash` | 96 | 5 | 8 | 5.2% |
| `grep` | 79 | 0 | 0 | 0% |
| `fetch` | 34 | 2 | 0 | 5.9% |
| `list` | 31 | 0 | 0 | 0% |
| `get_pr` | 17 | 0 | 0 | 0% |
| `check_merge_readiness` | 16 | 0 | 0 | 0% |
| `commit_and_push` | 15 | 1 | 0 | 6.7% |
| `get_issue_comments` | 14 | 0 | 0 | 0% |
| `get_check_runs` | 10 | 0 | 0 | 0% |
| `load_skill` | 10 | 0 | 0 | 0% |
| `create_pr` | 8 | 1 | 0 | 12.5% |
| `edit` | 8 | 0 | 0 | 0% |
| `get_pr_reviews` | 8 | 0 | 0 | 0% |
| `get_issue` | 7 | 0 | 0 | 0% |
| `get_pr_diff` | 7 | 0 | 0 | 0% |
| `glob` | 6 | 0 | 0 | 0% |
| `request_close_issue` | 6 | 0 | 0 | 0% |
| `get_branch` | 5 | 0 | 0 | 0% |
| `list_pr_review_comments` | 5 | 0 | 0 | 0% |
| `list_prs` | 4 | 0 | 0 | 0% |
| `merge_pr` | 4 | 0 | 0 | 0% |
| `search_issues` | 4 | 0 | 0 | 0% |
| `delegate_readonly` | 3 | 0 | 0 | 0% |
| `delegate` | 2 | 0 | 0 | 0% |
| `launch_sub_agent` | 2 | 0 | 0 | 0% |
| `list_issues` | 2 | 0 | 0 | 0% |
| `write` | 2 | 0 | 0 | 0% |
| `attach_file` | 1 | 1 | 0 | 100% |
| `create_root_issue` | 1 | 0 | 0 | 0% |
| `create_sub_issue` | 1 | 0 | 0 | 0% |
| `get_issue_family` | 1 | 0 | 0 | 0% |
| `merge_base_into_branch` | 1 | 0 | 0 | 0% |
| `return_to_parent` | 1 | 0 | 0 | 0% |
| `search_code` | 1 | 0 | 0 | 0% |
| `search_remote_code` | 1 | 1 | 0 | 100% |
| `sync_branch` | 1 | 1 | 0 | 100% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 72 | 75% |
| `edit` | 8 | 8.3% |
| `search` | 8 | 8.3% |
| `open` | 4 | 4.2% |
| `verify` | 4 | 4.2% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 9 | 90% |
| `web-search` | 1 | 10% |

## All time

35 sessions.

**Ran to an end without a report:** 5 of 31 sessions whose last run the core recorded as `completed` — 16.1%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

Neither figure covers 3 sessions with no run record at all — without one, neither question can be asked. Everything from before atoma recorded its runs is in there.

**14,134,664 tokens** over 25 runs that reported them, **98.2% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**84.6% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 375,111 | 1,297,961 | 1,490,172 | 1,490,172 | 14,134,664 |
| messages per session | 24 | 67 | 99 | 99 | 1,167 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 18 | 51.4% |
| `atomaton` | 10 | 28.6% |
| `engineer` | 6 | 17.1% |
| `architect` | 1 | 2.9% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 144 | 0 | 0 | 0% |
| `bash` | 96 | 5 | 8 | 5.2% |
| `grep` | 79 | 0 | 0 | 0% |
| `fetch` | 34 | 2 | 0 | 5.9% |
| `list` | 31 | 0 | 0 | 0% |
| `get_pr` | 17 | 0 | 0 | 0% |
| `check_merge_readiness` | 16 | 0 | 0 | 0% |
| `commit_and_push` | 15 | 1 | 0 | 6.7% |
| `get_issue_comments` | 14 | 0 | 0 | 0% |
| `get_check_runs` | 10 | 0 | 0 | 0% |
| `load_skill` | 10 | 0 | 0 | 0% |
| `create_pr` | 8 | 1 | 0 | 12.5% |
| `edit` | 8 | 0 | 0 | 0% |
| `get_pr_reviews` | 8 | 0 | 0 | 0% |
| `get_issue` | 7 | 0 | 0 | 0% |
| `get_pr_diff` | 7 | 0 | 0 | 0% |
| `glob` | 6 | 0 | 0 | 0% |
| `request_close_issue` | 6 | 0 | 0 | 0% |
| `get_branch` | 5 | 0 | 0 | 0% |
| `list_pr_review_comments` | 5 | 0 | 0 | 0% |
| `list_prs` | 4 | 0 | 0 | 0% |
| `merge_pr` | 4 | 0 | 0 | 0% |
| `search_issues` | 4 | 0 | 0 | 0% |
| `delegate_readonly` | 3 | 0 | 0 | 0% |
| `delegate` | 2 | 0 | 0 | 0% |
| `launch_sub_agent` | 2 | 0 | 0 | 0% |
| `list_issues` | 2 | 0 | 0 | 0% |
| `write` | 2 | 0 | 0 | 0% |
| `attach_file` | 1 | 1 | 0 | 100% |
| `create_root_issue` | 1 | 0 | 0 | 0% |
| `create_sub_issue` | 1 | 0 | 0 | 0% |
| `get_issue_family` | 1 | 0 | 0 | 0% |
| `merge_base_into_branch` | 1 | 0 | 0 | 0% |
| `return_to_parent` | 1 | 0 | 0 | 0% |
| `search_code` | 1 | 0 | 0 | 0% |
| `search_remote_code` | 1 | 1 | 0 | 100% |
| `sync_branch` | 1 | 1 | 0 | 100% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 72 | 75% |
| `edit` | 8 | 8.3% |
| `search` | 8 | 8.3% |
| `open` | 4 | 4.2% |
| `verify` | 4 | 4.2% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 9 | 90% |
| `web-search` | 1 | 10% |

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

A `@untrusted` row is counted from a file the run's shell commands can write.

| tool | times called | API calls | per call | by endpoint |
| --- | --- | --- | --- | --- |
| `atomaton-search-mcp/search_issues` | 4 | 15 | 3.8 | `api repos/:repo/issues` 7, `api repos/:repo/issues/:n/comments` 3, `api repos/:repo/issues/comments` 3, `api rate_limit` 2 |
| `atomaton-github-mcp/get_issue_comments` | 3 | 9 | 3.0 | `api graphql` 6, `issue view` 3 |
| `atomaton-github-mcp/check_merge_readiness` | 1 | 8 | 8.0 | `api repos/:repo/actions/runs` 1, `api repos/:repo/actions/workflows/atomaton-check.yml/runs` 1, `api repos/:repo/commits/9a4866d24357e29f9d27dac750efb9f32bdb577b/check-runs` 1, `api repos/:repo/compare/main...9a4866d24357e29f9d27dac750efb9f32bdb577b` 1, `api repos/:repo/issues/:n/comments` 1, `api repos/:repo/pulls/:n/files` 1, `api repos/:repo/rules/branches/main` 1, `pr view` 1 |
| `atomaton-github-mcp/commit_and_push` | 1 | 5 | 5.0 | `api repos/:repo/issues/:n/comments` 1, `api repos/:repo/pulls/:n/files` 1, `pr list` 1, `run list` 1, `workflow run` 1 |
| `atomaton-github-mcp/get_pr` | 3 | 3 | 1.0 | `pr view` 3 |
| `atomaton-github-mcp/list_prs` | 1 | 2 | 2.0 | `api graphql` 1, `pr list` 1 |
| `atomaton-github-mcp/get_check_runs` | 1 | 1 | 1.0 | `api repos/:repo/commits/9a4866d24357e29f9d27dac750efb9f32bdb577b/check-runs` 1 |
| `atomaton-github-mcp/get_pr_diff` | 1 | 1 | 1.0 | `api repos/:repo/pulls/:n` 1 |
| `atomaton-github-mcp/get_pr_reviews` | 1 | 1 | 1.0 | `pr view` 1 |
| `atomaton-files-mcp/read` | 91 | 0 | 0.0 |  |
| `atomaton-shell-mcp/bash@untrusted` | 8 | 0 | 0.0 |  |
| `atomaton-files-mcp/read@untrusted` | 5 | 0 | 0.0 |  |
| `atomaton-files-mcp/grep` | 4 | 0 | 0.0 |  |
| `atomaton-files-mcp/grep@untrusted` | 4 | 0 | 0.0 |  |
| `atomaton-web-mcp/fetch` | 3 | 0 | 0.0 |  |
| `atomaton-delegate-mcp/delegate` | 1 | 0 | 0.0 |  |
| `atomaton-files-mcp/glob` | 1 | 0 | 0.0 |  |
| `atomaton-files-mcp/glob@untrusted` | 1 | 0 | 0.0 |  |

### Last hour, all runs

| workflow | endpoint | calls |
| --- | --- | --- |
| **Atomaton Validate PR** | (all) | 59 |
| Atomaton Validate PR | `api graphql` | 10 |
| Atomaton Validate PR | `api repos/:repo/issues/:n/comments` | 10 |
| Atomaton Validate PR | `run list` | 8 |
| Atomaton Validate PR | `api repos/:repo/issues/:n` | 5 |
| Atomaton Validate PR | `api repos/:repo/commits/917ed6e07fd13c5abdccd93eaec7a1b3463b205e/check-runs` | 4 |
| Atomaton Validate PR | `pr view` | 4 |
| Atomaton Validate PR | `workflow run` | 3 |
| Atomaton Validate PR | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 2 |
| Atomaton Validate PR | `api repos/:repo/check-runs` | 2 |
| Atomaton Validate PR | `api repos/:repo/commits/8b2194c9711e3f7e0d926473d96e64de3e08878c/check-runs` | 2 |
| Atomaton Validate PR | `api repos/:repo/rules/branches/atomaton/issue-113` | 2 |
| Atomaton Validate PR | `workflow view` | 2 |
| Atomaton Validate PR | `api repos/:repo/actions/runs/:n` | 1 |
| Atomaton Validate PR | `api repos/:repo/actions/runs/:n/jobs` | 1 |
| Atomaton Validate PR | `api repos/:repo/check-runs/:n` | 1 |
| Atomaton Validate PR | `api repos/:repo/collaborators/yuma-seno/permission` | 1 |
| Atomaton Validate PR | `api repos/:repo/rules/branches/main` | 1 |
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
| **Atomaton Manual Comment** | (all) | 14 |
| Atomaton Manual Comment | `run list` | 4 |
| Atomaton Manual Comment | `api repos/:repo/collaborators/yuma-seno/permission` | 3 |
| Atomaton Manual Comment | `api repos/:repo/issues/:n/comments` | 3 |
| Atomaton Manual Comment | `api repos/:repo/issues/:n` | 2 |
| Atomaton Manual Comment | `api graphql` | 1 |
| Atomaton Manual Comment | `api repos/:repo/issues/comments/:n` | 1 |
| **Atomaton New Release** | (all) | 2 |
| Atomaton New Release | `api repos/:repo/releases/latest` | 1 |
| Atomaton New Release | `issue list` | 1 |
| **Atomaton Entry** | (all) | 1 |
| Atomaton Entry | `api repos/:repo/issues/:n` | 1 |

Total: 110 calls.

### By hour

| hour (UTC) | runs | calls | 304 | by workflow |
| --- | --- | --- | --- | --- |
| 2026-12-31 02:00 | 3 | 46 | 0 | Atomaton Patrol: 44, Atomaton New Release: 2 |
| 2026-12-31 03:00 | 3 | 46 | 0 | Atomaton Patrol: 44, Atomaton New Release: 2 |
| 2026-12-31 04:00 | 3 | 47 | 0 | Atomaton Patrol: 45, Atomaton New Release: 2 |
| 2026-12-31 05:00 | 3 | 45 | 0 | Atomaton Patrol: 43, Atomaton New Release: 2 |
| 2026-12-31 06:00 | 10 | 156 | 7 | Atomaton Patrol: 56, Atomaton Validate PR: 57, Atomaton PR Closed: 13, Atomaton Check: 7, Atomaton Deploy Entry: 0, Atomaton Update: 19, Atomaton New Release: 4 |
| 2026-12-31 07:00 | 8 | 110 | 16 | Atomaton Patrol: 34, Atomaton New Release: 2, Atomaton Entry: 1, Atomaton Manual Comment: 14, Atomaton Validate PR: 59 |

### Quotas by hour

Lowest `remaining` / `limit` GitHub returned in the hour. Jobs read it now and then, not after every call, so the real low can be lower. `unknown`: not read in that hour. A quota is shared by everything that uses its token, so figures of two repositories are not to be added.

| hour (UTC) | github.token core | github.token graphql | github.token search | github.token code_search | ATOMATON_UPDATE_TOKEN core | ATOMATON_UPDATE_TOKEN graphql |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-31 02:00 | 4992 / 5000 | 4998 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2026-12-31 03:00 | 4992 / 5000 | 4997 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2026-12-31 04:00 | 4986 / 5000 | 4994 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2026-12-31 05:00 | 4993 / 5000 | 4997 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2026-12-31 06:00 | 4940 / 5000 | 4986 / 5000 | 30 / 30 | 10 / 10 | 4980 / 5000 | 4932 / 5000 |
| 2026-12-31 07:00 | 4936 / 5000 | 4985 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |

### By run (latest 20)

| run | workflow / job | endpoint | calls | 304 | core.used Δ | graphql.used Δ |
| --- | --- | --- | --- | --- | --- | --- |
| **52906189422#1** |  |  | 2 | 0 |  |  |
| 52906189422 | Atomaton New Release / notify | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 52906189422 | Atomaton New Release / notify | `issue list` | 1 |  |  |  |
| **52909108678#1** |  |  | 25 | 0 | 8 | 3 |
| 52909108678 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 52909108678 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 52909108678 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 52909108678 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 52909108678 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 52909108678 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 52909108678 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 52909108678 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 2 |  |  |  |
| 52909108678 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 52909108678 | Atomaton Patrol / dashboard | `api graphql` | 5 |  |  |  |
| 52909108678 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **52912683091#1** |  |  | 19 | 0 | 6 | 2 |
| 52912683091 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 52912683091 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 52912683091 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 52912683091 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 52912683091 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 52912683091 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 52912683091 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 52912683091 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 1 |  |  |  |
| 52912683091 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 52912683091 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **52913968226#1** |  |  | 4 | 0 |  |  |
| 52913968226 | Atomaton New Release / notify | `api rate_limit` | 1 |  |  |  |
| 52913968226 | Atomaton New Release / notify | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 52913968226 | Atomaton New Release / notify | `pr list` | 1 |  |  |  |
| 52913968226 | Atomaton New Release / notify | `workflow run` | 1 |  |  |  |
| **52914038762#1** |  |  | 0 | 0 |  |  |
| **52913999051#1** |  |  | 19 | 0 |  |  |
| 52913999051 | Atomaton Update / update | `pr list` | 3 |  |  |  |
| 52913999051 | Atomaton Update / update | `api repos/:repo/issues/:n/comments` | 2 |  |  |  |
| 52913999051 | Atomaton Update / update | `release download` | 2 |  |  |  |
| 52913999051 | Atomaton Update / update | `api rate_limit` | 1 |  |  |  |
| 52913999051 | Atomaton Update / update | `api repos/:repo` | 1 |  |  |  |
| 52913999051 | Atomaton Update / update | `api repos/:repo/contents/.github/workflows/atomaton-pr-entry.yml` | 1 |  |  |  |
| 52913999051 | Atomaton Update / update | `api repos/:repo/pulls/:n/files` | 1 |  |  |  |
| 52913999051 | Atomaton Update / update | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 52913999051 | Atomaton Update / update | `api repos/:repo/statuses/6f0b2b6dbfdb084f7053b013c10ddfa4cbc1a680` | 1 |  |  |  |
| 52913999051 | Atomaton Update / update | `issue comment` | 1 |  |  |  |
| 52913999051 | Atomaton Update / update | `issue list` | 1 |  |  |  |
| 52913999051 | Atomaton Update / update | `pr create` | 1 |  |  |  |
| 52913999051 | Atomaton Update / update | `pr view` | 1 |  |  |  |
| 52913999051 | Atomaton Update / update | `run list` | 1 |  |  |  |
| 52913999051 | Atomaton Update / update | `workflow run` | 1 |  |  |  |
| **52914049610#1** |  |  | 18 | 1 |  |  |
| 52914049610 | Atomaton Validate PR / machinery | `release download` | 2 |  |  |  |
| 52914049610 | Atomaton Validate PR / machinery | `api repos/:repo/compare/d659a2eb1eb1d160496e556395a6f85022b9f1df...6f0b2b6dbfdb084f7053b013c10ddfa4cbc1a680` | 1 |  |  |  |
| 52914049610 | Atomaton Validate PR / machinery | `pr view` | 1 |  |  |  |
| 52914049610 | Atomaton Validate PR / validate | `release download` | 3 |  |  |  |
| 52914049610 | Atomaton Validate PR / validate | `api repos/:repo/commits/6f0b2b6dbfdb084f7053b013c10ddfa4cbc1a680/check-runs` | 2 |  |  |  |
| 52914049610 | Atomaton Validate PR / validate | `pr view` | 2 |  |  |  |
| 52914049610 | Atomaton Validate PR / validate | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 1 |  |  |  |
| 52914049610 | Atomaton Validate PR / validate | `api repos/:repo/check-runs` | 1 |  |  |  |
| 52914049610 | Atomaton Validate PR / validate | `api repos/:repo/compare/d659a2eb1eb1d160496e556395a6f85022b9f1df...6f0b2b6dbfdb084f7053b013c10ddfa4cbc1a680` | 1 |  |  |  |
| 52914049610 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 52914049610 | Atomaton Validate PR / validate | `issue list` | 1 |  |  |  |
| 52914049610 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
| 52914049610 | Atomaton Validate PR / validate | `workflow view` | 1 |  |  |  |
| **52914190979#1** |  |  | 7 | 0 |  |  |
| 52914190979 | Atomaton Check / atomaton-check | `api repos/:repo/commits/:sha/branches-where-head` | 1 |  |  |  |
| 52914190979 | Atomaton Check / signal-validation | `api repos/:repo/commits/6f0b2b6dbfdb084f7053b013c10ddfa4cbc1a680/check-runs` | 1 |  |  |  |
| 52914190979 | Atomaton Check / signal-validation | `api repos/:repo/issues/:n/comments` | 1 |  |  |  |
| 52914190979 | Atomaton Check / signal-validation | `api repos/:repo/pulls/:n/files` | 1 |  |  |  |
| 52914190979 | Atomaton Check / signal-validation | `pr view` | 1 |  |  |  |
| 52914190979 | Atomaton Check / signal-validation | `run list` | 1 |  |  |  |
| 52914190979 | Atomaton Check / signal-validation | `workflow run` | 1 |  |  |  |
| **52914329446#1** |  |  | 39 | 5 |  |  |
| 52914329446 | Atomaton Validate PR / machinery | `release download` | 2 |  |  |  |
| 52914329446 | Atomaton Validate PR / machinery | `api repos/:repo/compare/d659a2eb1eb1d160496e556395a6f85022b9f1df...6f0b2b6dbfdb084f7053b013c10ddfa4cbc1a680` | 1 |  |  |  |
| 52914329446 | Atomaton Validate PR / machinery | `pr view` | 1 |  |  |  |
| 52914329446 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n/comments` | 5 |  |  |  |
| 52914329446 | Atomaton Validate PR / validate | `pr view` | 3 |  |  |  |
| 52914329446 | Atomaton Validate PR / validate | `release download` | 3 |  |  |  |
| 52914329446 | Atomaton Validate PR / validate | `api repos/:repo/commits/6f0b2b6dbfdb084f7053b013c10ddfa4cbc1a680/check-runs` | 2 |  |  |  |
| 52914329446 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n` | 2 |  |  |  |
| 52914329446 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n` | 1 |  |  |  |
| 52914329446 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n/jobs` | 1 |  |  |  |
| 52914329446 | Atomaton Validate PR / validate | `api repos/:repo/check-runs/:n` | 1 |  |  |  |
| 52914329446 | Atomaton Validate PR / validate | `api repos/:repo/commits/6f0b2b6dbfdb084f7053b013c10ddfa4cbc1a680/statuses` | 1 |  |  |  |
| 52914329446 | Atomaton Validate PR / validate | `api repos/:repo/compare/d659a2eb1eb1d160496e556395a6f85022b9f1df...6f0b2b6dbfdb084f7053b013c10ddfa4cbc1a680` | 1 |  |  |  |
| 52914329446 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 52914329446 | Atomaton Validate PR / validate | `issue list` | 1 |  |  |  |
| 52914329446 | Atomaton Validate PR / auto-merge | `pr view` | 2 |  |  |  |
| 52914329446 | Atomaton Validate PR / auto-merge | `api rate_limit` | 1 |  |  |  |
| 52914329446 | Atomaton Validate PR / auto-merge | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 52914329446 | Atomaton Validate PR / auto-merge | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 1 |  |  |  |
| 52914329446 | Atomaton Validate PR / auto-merge | `api repos/:repo/commits/6f0b2b6dbfdb084f7053b013c10ddfa4cbc1a680/check-runs` | 1 |  |  |  |
| 52914329446 | Atomaton Validate PR / auto-merge | `api repos/:repo/commits/6f0b2b6dbfdb084f7053b013c10ddfa4cbc1a680/statuses` | 1 |  |  |  |
| 52914329446 | Atomaton Validate PR / auto-merge | `api repos/:repo/compare/main...6f0b2b6dbfdb084f7053b013c10ddfa4cbc1a680` | 1 |  |  |  |
| 52914329446 | Atomaton Validate PR / auto-merge | `api repos/:repo/issues/:n/comments` | 1 |  |  |  |
| 52914329446 | Atomaton Validate PR / auto-merge | `api repos/:repo/pulls` | 1 |  |  |  |
| 52914329446 | Atomaton Validate PR / auto-merge | `api repos/:repo/pulls/:n/files` | 1 |  |  |  |
| 52914329446 | Atomaton Validate PR / auto-merge | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 52914329446 | Atomaton Validate PR / auto-merge | `pr merge` | 1 |  |  |  |
| **52914527583#1** |  |  | 0 | 0 |  |  |
| **52914527608#1** |  |  | 13 | 1 |  |  |
| 52914527608 | Atomaton PR Closed / freeze-guard | `api repos/:repo/issues/:n` | 2 |  |  |  |
| 52914527608 | Atomaton PR Closed / freeze-guard | `api repos/:repo/issues/:n/comments` | 1 |  |  |  |
| 52914527608 | Atomaton PR Closed / reinvoke-origin-agent | `api repos/:repo/issues/:n` | 2 |  |  |  |
| 52914527608 | Atomaton PR Closed / reinvoke-origin-agent | `api repos/:repo/issues/:n/comments` | 2 |  |  |  |
| 52914527608 | Atomaton PR Closed / reinvoke-origin-agent | `pr view` | 1 |  |  |  |
| 52914527608 | Atomaton PR Closed / stop-run | `api repos/:repo/issues/:n/comments` | 1 |  |  |  |
| 52914527608 | Atomaton PR Closed / strip-turn-labels | `api repos/:repo/commits/6f0b2b6dbfdb084f7053b013c10ddfa4cbc1a680/check-runs` | 1 |  |  |  |
| 52914527608 | Atomaton PR Closed / strip-turn-labels | `api repos/:repo/issues/:n` | 1 |  |  |  |
| 52914527608 | Atomaton PR Closed / strip-turn-labels | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 52914527608 | Atomaton PR Closed / strip-turn-labels | `pr view` | 1 |  |  |  |
| **52917375029#1** |  |  | 37 | 0 | 20 | 5 |
| 52917375029 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 52917375029 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 52917375029 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 52917375029 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 52917375029 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 52917375029 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 14 |  |  |  |
| 52917375029 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 52917375029 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 52917375029 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 52917375029 | Atomaton Patrol / dashboard | `api graphql` | 5 |  |  |  |
| 52917375029 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **52920137719#1** |  |  | 20 | 0 | 4 | 1 |
| 52920137719 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 52920137719 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 52920137719 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 52920137719 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 52920137719 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 52920137719 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 52920137719 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 52920137719 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 2 |  |  |  |
| 52920137719 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 52920137719 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **52920962574#1** |  |  | 2 | 0 |  |  |
| 52920962574 | Atomaton New Release / notify | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 52920962574 | Atomaton New Release / notify | `issue list` | 1 |  |  |  |
| **52924013657#1** |  |  | 14 | 0 | 3 | 2 |
| 52924013657 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 52924013657 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 52924013657 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 52924013657 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 1 |  |  |  |
| 52924013657 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 52924013657 | Atomaton Patrol / dashboard | `api graphql` | 5 |  |  |  |
| 52924013657 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **52925199814#1** |  |  | 1 | 0 |  |  |
| 52925199814 | Atomaton Entry / route | `api repos/:repo/issues/:n` | 1 |  |  |  |
| **52925205855#1** |  |  | 14 | 5 |  |  |
| 52925205855 | Atomaton Manual Comment / parse | `run list` | 4 |  |  |  |
| 52925205855 | Atomaton Manual Comment / parse | `api repos/:repo/collaborators/yuma-seno/permission` | 3 |  |  |  |
| 52925205855 | Atomaton Manual Comment / parse | `api repos/:repo/issues/:n/comments` | 3 |  |  |  |
| 52925205855 | Atomaton Manual Comment / parse | `api repos/:repo/issues/:n` | 2 |  |  |  |
| 52925205855 | Atomaton Manual Comment / parse | `api graphql` | 1 |  |  |  |
| 52925205855 | Atomaton Manual Comment / parse | `api repos/:repo/issues/comments/:n` | 1 |  |  |  |
| **52926280874#1** |  |  | 8 | 1 |  |  |
| 52926280874 | Atomaton Validate PR / validate | `api repos/:repo/commits/917ed6e07fd13c5abdccd93eaec7a1b3463b205e/check-runs` | 2 |  |  |  |
| 52926280874 | Atomaton Validate PR / validate | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 1 |  |  |  |
| 52926280874 | Atomaton Validate PR / validate | `api repos/:repo/check-runs` | 1 |  |  |  |
| 52926280874 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/atomaton/issue-113` | 1 |  |  |  |
| 52926280874 | Atomaton Validate PR / validate | `pr view` | 1 |  |  |  |
| 52926280874 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
| 52926280874 | Atomaton Validate PR / validate | `workflow view` | 1 |  |  |  |
| **52926497422#1** |  |  | 43 | 9 |  |  |
| 52926497422 | Atomaton Validate PR / validate | `api graphql` | 10 |  |  |  |
| 52926497422 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n/comments` | 10 |  |  |  |
| 52926497422 | Atomaton Validate PR / validate | `run list` | 8 |  |  |  |
| 52926497422 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n` | 5 |  |  |  |
| 52926497422 | Atomaton Validate PR / validate | `api repos/:repo/commits/917ed6e07fd13c5abdccd93eaec7a1b3463b205e/check-runs` | 2 |  |  |  |
| 52926497422 | Atomaton Validate PR / validate | `pr view` | 2 |  |  |  |
| 52926497422 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n` | 1 |  |  |  |
| 52926497422 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n/jobs` | 1 |  |  |  |
| 52926497422 | Atomaton Validate PR / validate | `api repos/:repo/check-runs/:n` | 1 |  |  |  |
| 52926497422 | Atomaton Validate PR / validate | `api repos/:repo/collaborators/yuma-seno/permission` | 1 |  |  |  |
| 52926497422 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/atomaton/issue-113` | 1 |  |  |  |
| 52926497422 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
| **52927305094#1** |  |  | 8 | 1 |  |  |
| 52927305094 | Atomaton Validate PR / validate | `api repos/:repo/commits/8b2194c9711e3f7e0d926473d96e64de3e08878c/check-runs` | 2 |  |  |  |
| 52927305094 | Atomaton Validate PR / validate | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 1 |  |  |  |
| 52927305094 | Atomaton Validate PR / validate | `api repos/:repo/check-runs` | 1 |  |  |  |
| 52927305094 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 52927305094 | Atomaton Validate PR / validate | `pr view` | 1 |  |  |  |
| 52927305094 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
| 52927305094 | Atomaton Validate PR / validate | `workflow view` | 1 |  |  |  |
