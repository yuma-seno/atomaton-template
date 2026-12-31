# Agent metrics

Read from the sessions stored on this branch. Nothing here is recorded specially: every number is something the agents already wrote down while working.

Generated 2026-12-31.

A session appears in a dated window only if it recorded when its runs ended. Sessions from before run recording existed are counted under All time alone, so the dated windows are thinner than the project was — that gap closes as new sessions arrive, not by anything changing here.

## Runs

| window | runs | gave up | median seconds | longest | median round trips | median seconds each |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Last 7 days | 24 | 4.2% | 40 | 302 | 5 | 9.0 |
| Last 30 days | 49 | 2% | 30 | 391 | 4 | 7.5 |
| Last year | 59 | 3.4% | 37 | 3,201 | 5 | 7.7 |
| All time | 59 | 3.4% | 37 | 3,201 | 5 | 7.7 |

**Gave up** is every ending that is not `completed` — a ceiling reached, a person asking, a provider hanging up, a loop cut short. Each one is a mechanism deciding the run should not continue, which is worth watching whether or not it was right.

What is left over is not the same as work delivered. `completed` is the core saying its own loop ended rather than being stopped — it says nothing about whether the run produced a report. **Ran to an end without a report**, in each window below, is that question asked separately.

| ended because | runs |
| --- | ---: |
| `completed` | 57 |
| `stopped` | 2 |

## Last 7 days

15 sessions.

**Ran to an end without a report:** 6 of 14 sessions whose last run the core recorded as `completed` — 42.9%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**2,910,251 tokens** over 6 runs that reported them, **98.9% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**72.2% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 188,308 | 1,383,298 | 1,383,298 | 1,383,298 | 2,910,251 |
| messages per session | 28 | 49 | 77 | 77 | 466 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 6 | 40% |
| `engineer` | 5 | 33.3% |
| `atomaton` | 4 | 26.7% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 51 | 0 | 0 | 0% |
| `bash` | 28 | 3 | 0 | 10.7% |
| `load_skill` | 9 | 0 | 0 | 0% |
| `fetch` | 8 | 0 | 0 | 0% |
| `get_issue_comments` | 7 | 0 | 0 | 0% |
| `check_merge_readiness` | 6 | 0 | 0 | 0% |
| `get_pr` | 6 | 0 | 0 | 0% |
| `grep` | 6 | 0 | 0 | 0% |
| `launch_sub_agent` | 6 | 0 | 0 | 0% |
| `commit_and_push` | 5 | 0 | 0 | 0% |
| `create_pr` | 4 | 0 | 0 | 0% |
| `create_sub_issue` | 4 | 0 | 0 | 0% |
| `get_issue` | 4 | 0 | 0 | 0% |
| `get_pr_reviews` | 4 | 0 | 0 | 0% |
| `search_issues` | 4 | 0 | 0 | 0% |
| `list_prs` | 3 | 0 | 0 | 0% |
| `merge_pr` | 3 | 0 | 0 | 0% |
| `request_close_issue` | 3 | 0 | 0 | 0% |
| `delegate` | 2 | 0 | 0 | 0% |
| `get_issue_family` | 2 | 0 | 0 | 0% |
| `return_to_parent` | 2 | 0 | 0 | 0% |
| `write` | 2 | 0 | 0 | 0% |
| `get_check_runs` | 1 | 0 | 0 | 0% |
| `get_pr_diff` | 1 | 0 | 0 | 0% |
| `list` | 1 | 0 | 0 | 0% |
| `list_issues` | 1 | 0 | 0 | 0% |
| `merge_base_into_branch` | 1 | 0 | 0 | 0% |
| `update_pr` | 1 | 0 | 0 | 0% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 24 | 85.7% |
| `edit` | 4 | 14.3% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 9 | 100% |

## Last 30 days

36 sessions.

**Ran to an end without a report:** 9 of 35 sessions whose last run the core recorded as `completed` — 25.7%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**10,002,738 tokens** over 23 runs that reported them, **98.3% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**84.3% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 188,308 | 1,297,961 | 1,490,172 | 1,490,172 | 10,002,738 |
| messages per session | 23 | 60 | 84 | 84 | 1,029 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 16 | 44.4% |
| `atomaton` | 10 | 27.8% |
| `engineer` | 9 | 25% |
| `architect` | 1 | 2.8% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 110 | 0 | 0 | 0% |
| `bash` | 62 | 4 | 2 | 6.5% |
| `grep` | 54 | 0 | 0 | 0% |
| `fetch` | 22 | 1 | 0 | 4.5% |
| `list` | 20 | 0 | 0 | 0% |
| `check_merge_readiness` | 16 | 0 | 0 | 0% |
| `get_pr` | 16 | 0 | 0 | 0% |
| `load_skill` | 14 | 0 | 0 | 0% |
| `get_issue_comments` | 13 | 0 | 0 | 0% |
| `commit_and_push` | 12 | 0 | 0 | 0% |
| `get_issue` | 9 | 0 | 0 | 0% |
| `create_pr` | 8 | 1 | 0 | 12.5% |
| `get_pr_reviews` | 8 | 0 | 0 | 0% |
| `get_check_runs` | 7 | 0 | 0 | 0% |
| `get_pr_diff` | 7 | 0 | 0 | 0% |
| `request_close_issue` | 7 | 0 | 0 | 0% |
| `launch_sub_agent` | 6 | 0 | 0 | 0% |
| `merge_pr` | 6 | 0 | 0 | 0% |
| `list_prs` | 5 | 0 | 0 | 0% |
| `create_sub_issue` | 4 | 0 | 0 | 0% |
| `glob` | 4 | 0 | 0 | 0% |
| `list_pr_review_comments` | 4 | 0 | 0 | 0% |
| `search_issues` | 4 | 0 | 0 | 0% |
| `edit` | 3 | 0 | 0 | 0% |
| `get_branch` | 3 | 0 | 0 | 0% |
| `delegate` | 2 | 0 | 0 | 0% |
| `delegate_readonly` | 2 | 0 | 0 | 0% |
| `get_issue_family` | 2 | 0 | 0 | 0% |
| `return_to_parent` | 2 | 0 | 0 | 0% |
| `write` | 2 | 0 | 0 | 0% |
| `list_issues` | 1 | 0 | 0 | 0% |
| `merge_base_into_branch` | 1 | 0 | 0 | 0% |
| `sync_branch` | 1 | 1 | 0 | 100% |
| `update_pr` | 1 | 0 | 0 | 0% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 54 | 87.1% |
| `edit` | 7 | 11.3% |
| `search` | 1 | 1.6% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 13 | 92.9% |
| `web-search` | 1 | 7.1% |

## Last year

42 sessions.

**Ran to an end without a report:** 9 of 40 sessions whose last run the core recorded as `completed` — 22.5%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**14,674,961 tokens** over 29 runs that reported them, **98.2% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**84.6% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 294,048 | 1,297,961 | 1,490,172 | 1,490,172 | 14,674,961 |
| messages per session | 28 | 66 | 99 | 99 | 1,421 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 19 | 45.2% |
| `atomaton` | 13 | 31% |
| `engineer` | 9 | 21.4% |
| `architect` | 1 | 2.4% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 165 | 0 | 0 | 0% |
| `bash` | 112 | 8 | 8 | 7.1% |
| `grep` | 83 | 0 | 0 | 0% |
| `fetch` | 39 | 2 | 0 | 5.1% |
| `list` | 32 | 0 | 0 | 0% |
| `get_pr` | 21 | 0 | 0 | 0% |
| `check_merge_readiness` | 20 | 0 | 0 | 0% |
| `commit_and_push` | 18 | 1 | 0 | 5.6% |
| `get_issue_comments` | 18 | 0 | 0 | 0% |
| `load_skill` | 18 | 0 | 0 | 0% |
| `get_pr_reviews` | 11 | 0 | 0 | 0% |
| `create_pr` | 10 | 1 | 0 | 10% |
| `get_check_runs` | 10 | 0 | 0 | 0% |
| `get_issue` | 9 | 0 | 0 | 0% |
| `edit` | 8 | 0 | 0 | 0% |
| `get_pr_diff` | 8 | 0 | 0 | 0% |
| `request_close_issue` | 8 | 0 | 0 | 0% |
| `glob` | 6 | 0 | 0 | 0% |
| `launch_sub_agent` | 6 | 0 | 0 | 0% |
| `list_prs` | 6 | 0 | 0 | 0% |
| `merge_pr` | 6 | 0 | 0 | 0% |
| `get_branch` | 5 | 0 | 0 | 0% |
| `list_pr_review_comments` | 5 | 0 | 0 | 0% |
| `create_sub_issue` | 4 | 0 | 0 | 0% |
| `search_issues` | 4 | 0 | 0 | 0% |
| `write` | 4 | 0 | 0 | 0% |
| `delegate_readonly` | 3 | 0 | 0 | 0% |
| `delegate` | 2 | 0 | 0 | 0% |
| `get_issue_family` | 2 | 0 | 0 | 0% |
| `list_issues` | 2 | 0 | 0 | 0% |
| `return_to_parent` | 2 | 0 | 0 | 0% |
| `attach_file` | 1 | 1 | 0 | 100% |
| `create_root_issue` | 1 | 0 | 0 | 0% |
| `merge_base_into_branch` | 1 | 0 | 0 | 0% |
| `search_code` | 1 | 0 | 0 | 0% |
| `search_remote_code` | 1 | 1 | 0 | 100% |
| `sync_branch` | 1 | 1 | 0 | 100% |
| `update_pr` | 1 | 0 | 0 | 0% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 87 | 77.7% |
| `edit` | 9 | 8% |
| `search` | 8 | 7.1% |
| `open` | 4 | 3.6% |
| `verify` | 4 | 3.6% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 17 | 94.4% |
| `web-search` | 1 | 5.6% |

## All time

50 sessions.

**Ran to an end without a report:** 9 of 40 sessions whose last run the core recorded as `completed` — 22.5%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

Neither figure covers 8 sessions with no run record at all — without one, neither question can be asked. Everything from before atoma recorded its runs is in there.

**14,674,961 tokens** over 29 runs that reported them, **98.2% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**84.6% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 294,048 | 1,297,961 | 1,490,172 | 1,490,172 | 14,674,961 |
| messages per session | 21 | 66 | 99 | 99 | 1,461 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 27 | 54% |
| `atomaton` | 13 | 26% |
| `engineer` | 9 | 18% |
| `architect` | 1 | 2% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 165 | 0 | 0 | 0% |
| `bash` | 112 | 8 | 8 | 7.1% |
| `grep` | 83 | 0 | 0 | 0% |
| `fetch` | 39 | 2 | 0 | 5.1% |
| `list` | 32 | 0 | 0 | 0% |
| `get_pr` | 21 | 0 | 0 | 0% |
| `check_merge_readiness` | 20 | 0 | 0 | 0% |
| `commit_and_push` | 18 | 1 | 0 | 5.6% |
| `get_issue_comments` | 18 | 0 | 0 | 0% |
| `load_skill` | 18 | 0 | 0 | 0% |
| `get_pr_reviews` | 11 | 0 | 0 | 0% |
| `create_pr` | 10 | 1 | 0 | 10% |
| `get_check_runs` | 10 | 0 | 0 | 0% |
| `get_issue` | 9 | 0 | 0 | 0% |
| `edit` | 8 | 0 | 0 | 0% |
| `get_pr_diff` | 8 | 0 | 0 | 0% |
| `request_close_issue` | 8 | 0 | 0 | 0% |
| `glob` | 6 | 0 | 0 | 0% |
| `launch_sub_agent` | 6 | 0 | 0 | 0% |
| `list_prs` | 6 | 0 | 0 | 0% |
| `merge_pr` | 6 | 0 | 0 | 0% |
| `get_branch` | 5 | 0 | 0 | 0% |
| `list_pr_review_comments` | 5 | 0 | 0 | 0% |
| `create_sub_issue` | 4 | 0 | 0 | 0% |
| `search_issues` | 4 | 0 | 0 | 0% |
| `write` | 4 | 0 | 0 | 0% |
| `delegate_readonly` | 3 | 0 | 0 | 0% |
| `delegate` | 2 | 0 | 0 | 0% |
| `get_issue_family` | 2 | 0 | 0 | 0% |
| `list_issues` | 2 | 0 | 0 | 0% |
| `return_to_parent` | 2 | 0 | 0 | 0% |
| `attach_file` | 1 | 1 | 0 | 100% |
| `create_root_issue` | 1 | 0 | 0 | 0% |
| `merge_base_into_branch` | 1 | 0 | 0 | 0% |
| `search_code` | 1 | 0 | 0 | 0% |
| `search_remote_code` | 1 | 1 | 0 | 100% |
| `sync_branch` | 1 | 1 | 0 | 100% |
| `update_pr` | 1 | 0 | 0 | 0% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 87 | 77.7% |
| `edit` | 9 | 8% |
| `search` | 8 | 7.1% |
| `open` | 4 | 3.6% |
| `verify` | 4 | 3.6% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 17 | 94.4% |
| `web-search` | 1 | 5.6% |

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
| `atomaton-mcp-server/launch_sub_agent` | 6 | 193 | 32.2 | `api graphql` 60, `api repos/:repo/issues/:n/comments` 49, `api repos/:repo/issues/:n` 37, `issue comment` 8, `workflow run` 7, `api repos/:repo/collaborators/yuma-seno/permission` 6, `issue edit` 5, `label create` 5, `run list` 4, `api repos/:repo/actions/workflows/atomaton-check.yml/runs` 2, `api repos/:repo/collaborators` 2, `api repos/:repo/git/ref/heads/atomaton/issue-113` 2, `api repos/:repo/git/ref/heads/atomaton/issue-121` 2, `api repos/:repo/git/ref/heads/atomaton/issue-117` 1, `api repos/:repo/git/ref/heads/atomaton/issue-119` 1, `issue reopen` 1, `workflow view` 1 |
| `atomaton-github-mcp/merge_pr` | 3 | 140 | 46.7 | `api graphql` 38, `api repos/:repo/issues/:n/comments` 36, `api repos/:repo/issues/:n` 30, `api repos/:repo/actions/runs` 3, `api repos/:repo/actions/workflows/atomaton-check.yml/runs` 3, `api repos/:repo/collaborators/yuma-seno/permission` 3, `api repos/:repo/pulls` 3, `api repos/:repo/pulls/:n/files` 3, `pr merge` 3, `pr view` 3, `workflow run` 3, `api repos/:repo/commits/8b2194c9711e3f7e0d926473d96e64de3e08878c/check-runs` 1, `api repos/:repo/commits/917ed6e07fd13c5abdccd93eaec7a1b3463b205e/check-runs` 1, `api repos/:repo/commits/f76ae53a60cb2030587b26e9162907aa2f8e0473/check-runs` 1, `api repos/:repo/compare/atomaton/issue-113...917ed6e07fd13c5abdccd93eaec7a1b3463b205e` 1, `api repos/:repo/compare/atomaton/issue-121...f76ae53a60cb2030587b26e9162907aa2f8e0473` 1, `api repos/:repo/compare/main...8b2194c9711e3f7e0d926473d96e64de3e08878c` 1, `api repos/:repo/git/refs/heads/atomaton/issue-113` 1, `api repos/:repo/git/refs/heads/atomaton/issue-114` 1, `api repos/:repo/git/refs/heads/atomaton/issue-122` 1, `api repos/:repo/rules/branches/atomaton/issue-113` 1, `api repos/:repo/rules/branches/atomaton/issue-121` 1, `api repos/:repo/rules/branches/main` 1 |
| `atomaton-github-mcp/create_pr` | 4 | 120 | 30.0 | `api graphql` 34, `api repos/:repo/issues/:n/comments` 28, `api repos/:repo/issues/:n` 24, `api repos/:repo/collaborators` 4, `api repos/:repo/issues/comments/:n` 4, `api repos/:repo/pulls/:n/files` 4, `issue comment` 4, `pr create` 4, `run list` 4, `workflow run` 4, `api repos/:repo/collaborators/yuma-seno/permission` 2, `api repos/:repo/pulls` 2, `api repos/:repo/git/matching-refs/heads/atomaton/issue-113` 1, `api repos/:repo/git/matching-refs/heads/atomaton/issue-121` 1 |
| `atomaton-github-mcp/return_to_parent` | 2 | 103 | 51.5 | `api graphql` 56, `api repos/:repo/issues/:n/comments` 26, `api repos/:repo/issues/:n` 12, `issue comment` 4, `issue close` 2, `workflow run` 2, `api repos/:repo/collaborators/yuma-seno/permission` 1 |
| `atomaton-github-mcp/request_close_issue` | 3 | 98 | 32.7 | `api graphql` 42, `api repos/:repo/issues/:n/comments` 23, `api repos/:repo/issues/:n` 15, `issue comment` 5, `api repos/:repo/collaborators/yuma-seno/permission` 3, `issue view` 3, `issue close` 2, `workflow run` 2, `api repos/:repo/git/matching-refs/heads/atomaton/issue-113` 1, `api repos/:repo/git/matching-refs/heads/atomaton/issue-114` 1, `api repos/:repo/git/matching-refs/heads/atomaton/issue-122` 1 |
| `atomaton-github-mcp/create_sub_issue` | 4 | 52 | 13.0 | `api graphql` 16, `api repos/:repo/issues/:n` 8, `api repos/:repo/issues/:n/comments` 8, `api repos/:repo/collaborators` 4, `api repos/:repo/collaborators/yuma-seno/permission` 4, `issue create` 4, `issue list` 4, `label create` 4 |
| `atomaton-github-mcp/check_merge_readiness` | 5 | 46 | 9.2 | `api graphql` 6, `api repos/:repo/actions/runs` 5, `api repos/:repo/actions/workflows/atomaton-check.yml/runs` 5, `api repos/:repo/issues/:n/comments` 5, `api repos/:repo/pulls/:n/files` 5, `pr view` 5, `api repos/:repo/rules/branches/main` 3, `api repos/:repo/commits/0a4ff17a1a313cec81656042dfa0b88ed790c061/check-runs` 1, `api repos/:repo/commits/8b2194c9711e3f7e0d926473d96e64de3e08878c/check-runs` 1, `api repos/:repo/commits/917ed6e07fd13c5abdccd93eaec7a1b3463b205e/check-runs` 1, `api repos/:repo/commits/9a4866d24357e29f9d27dac750efb9f32bdb577b/check-runs` 1, `api repos/:repo/commits/f76ae53a60cb2030587b26e9162907aa2f8e0473/check-runs` 1, `api repos/:repo/compare/atomaton/issue-113...917ed6e07fd13c5abdccd93eaec7a1b3463b205e` 1, `api repos/:repo/compare/atomaton/issue-121...f76ae53a60cb2030587b26e9162907aa2f8e0473` 1, `api repos/:repo/compare/main...0a4ff17a1a313cec81656042dfa0b88ed790c061` 1, `api repos/:repo/compare/main...8b2194c9711e3f7e0d926473d96e64de3e08878c` 1, `api repos/:repo/compare/main...9a4866d24357e29f9d27dac750efb9f32bdb577b` 1, `api repos/:repo/rules/branches/atomaton/issue-113` 1, `api repos/:repo/rules/branches/atomaton/issue-121` 1 |
| `atomaton-github-mcp/commit_and_push` | 4 | 46 | 11.5 | `api graphql` 15, `api repos/:repo/issues/:n/comments` 7, `api repos/:repo/issues/:n` 6, `pr list` 4, `api repos/:repo/collaborators/yuma-seno/permission` 3, `api repos/:repo/git/refs` 2, `api repos/:repo/pulls` 2, `api repos/:repo/git/matching-refs/heads/atomaton/issue-113` 1, `api repos/:repo/git/matching-refs/heads/atomaton/issue-114` 1, `api repos/:repo/git/matching-refs/heads/atomaton/issue-121` 1, `api repos/:repo/git/matching-refs/heads/atomaton/issue-122` 1, `api repos/:repo/pulls/:n/files` 1, `run list` 1, `workflow run` 1 |
| `atomaton-github-mcp/get_issue_comments` | 6 | 23 | 3.8 | `api graphql` 17, `issue view` 6 |
| `atomaton-github-mcp/get_issue` | 4 | 17 | 4.3 | `api graphql` 13, `issue view` 4 |
| `atomaton-search-mcp/search_issues` | 4 | 15 | 3.8 | `api repos/:repo/issues` 7, `api repos/:repo/issues/:n/comments` 3, `api repos/:repo/issues/comments` 3, `api rate_limit` 2 |
| `atomaton-github-mcp/get_pr` | 8 | 8 | 1.0 | `pr view` 8 |
| `atomaton-github-mcp/merge_base_into_branch` | 1 | 6 | 6.0 | `api graphql` 3, `api repos/:repo/collaborators/yuma-seno/permission` 1, `api repos/:repo/issues/:n` 1, `api repos/:repo/issues/:n/comments` 1 |
| `atomaton-github-mcp/get_pr_reviews` | 5 | 5 | 1.0 | `pr view` 5 |
| `atomaton-github-mcp/list_prs` | 2 | 4 | 2.0 | `api graphql` 2, `pr list` 2 |
| `atomaton-github-mcp/get_check_runs` | 1 | 1 | 1.0 | `api repos/:repo/commits/9a4866d24357e29f9d27dac750efb9f32bdb577b/check-runs` 1 |
| `atomaton-github-mcp/get_pr_diff` | 1 | 1 | 1.0 | `api repos/:repo/pulls/:n` 1 |
| `atomaton-github-mcp/list_issues` | 1 | 1 | 1.0 | `issue list` 1 |
| `atomaton-files-mcp/read` | 92 | 0 | 0.0 |  |
| `atomaton-files-mcp/read@untrusted` | 41 | 0 | 0.0 |  |
| `atomaton-shell-mcp/bash@untrusted` | 20 | 0 | 0.0 |  |
| `atomaton-files-mcp/grep@untrusted` | 9 | 0 | 0.0 |  |
| `atomaton-files-mcp/grep` | 7 | 0 | 0.0 |  |
| `atomaton-files-mcp/list@untrusted` | 7 | 0 | 0.0 |  |
| `atomaton-files-mcp/edit@untrusted` | 5 | 0 | 0.0 |  |
| `atomaton-web-mcp/fetch` | 4 | 0 | 0.0 |  |
| `atomaton-delegate-mcp/delegate` | 2 | 0 | 0.0 |  |
| `atomaton-files-mcp/write` | 2 | 0 | 0.0 |  |
| `atomaton-github-mcp/get_issue_family` | 2 | 0 | 0.0 |  |
| `atomaton-delegate-mcp/delegate_large` | 1 | 0 | 0.0 |  |
| `atomaton-files-mcp/glob` | 1 | 0 | 0.0 |  |
| `atomaton-files-mcp/glob@untrusted` | 1 | 0 | 0.0 |  |
| `atomaton-files-mcp/list` | 1 | 0 | 0.0 |  |
| `atomaton-files-mcp/write@untrusted` | 1 | 0 | 0.0 |  |

### Last hour, all runs

| workflow | endpoint | calls |
| --- | --- | --- |
| **Atomaton Validate PR** | (all) | 111 |
| Atomaton Validate PR | `api repos/:repo/issues/:n/comments` | 21 |
| Atomaton Validate PR | `release download` | 15 |
| Atomaton Validate PR | `pr view` | 13 |
| Atomaton Validate PR | `run list` | 8 |
| Atomaton Validate PR | `api repos/:repo/commits/8fb4927e56057c960f9404aaaca3496f7e7a68eb/check-runs` | 7 |
| Atomaton Validate PR | `api repos/:repo/issues/:n` | 7 |
| Atomaton Validate PR | `api repos/:repo/rules/branches/main` | 5 |
| Atomaton Validate PR | `issue list` | 5 |
| Atomaton Validate PR | `api repos/:repo/actions/runs/:n` | 4 |
| Atomaton Validate PR | `api repos/:repo/commits/0e6ecb7c36c31eeb3c4b22a718029da35f3ee8b0/check-runs` | 4 |
| Atomaton Validate PR | `api repos/:repo/actions/runs/:n/jobs` | 3 |
| Atomaton Validate PR | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 3 |
| Atomaton Validate PR | `api repos/:repo/check-runs/:n` | 3 |
| Atomaton Validate PR | `api repos/:repo/compare/c424f99c4546765a90b1169cc8f48f2130863a74...8fb4927e56057c960f9404aaaca3496f7e7a68eb` | 3 |
| Atomaton Validate PR | `workflow run` | 3 |
| Atomaton Validate PR | `api repos/:repo/check-runs` | 2 |
| Atomaton Validate PR | `api repos/:repo/compare/c424f99c4546765a90b1169cc8f48f2130863a74...0e6ecb7c36c31eeb3c4b22a718029da35f3ee8b0` | 2 |
| Atomaton Validate PR | `workflow view` | 2 |
| Atomaton Validate PR | `api repos/:repo/commits/0e6ecb7c36c31eeb3c4b22a718029da35f3ee8b0/statuses` | 1 |
| **Atomaton Patrol** | (all) | 33 |
| Atomaton Patrol | `api rate_limit` | 11 |
| Atomaton Patrol | `api graphql` | 5 |
| Atomaton Patrol | `api repos/:repo/actions/artifacts` | 4 |
| Atomaton Patrol | `api repos/:repo/issues` | 4 |
| Atomaton Patrol | `api repos/:repo/actions/artifacts/:n/zip` | 2 |
| Atomaton Patrol | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 2 |
| Atomaton Patrol | `api repos/:repo/issues/comments` | 2 |
| Atomaton Patrol | `issue list` | 2 |
| Atomaton Patrol | `api repos/:repo/actions/runs` | 1 |

Total: 144 calls.

### By hour

| hour (UTC) | runs | calls | 304 | by workflow |
| --- | --- | --- | --- | --- |
| 2026-12-31 12:00 | 3 | 45 | 0 | Atomaton Patrol: 43, Atomaton New Release: 2 |
| 2026-12-31 13:00 | 3 | 46 | 0 | Atomaton Patrol: 44, Atomaton New Release: 2 |
| 2026-12-31 14:00 | 3 | 46 | 0 | Atomaton Patrol: 44, Atomaton New Release: 2 |
| 2026-12-31 15:00 | 3 | 46 | 0 | Atomaton Patrol: 44, Atomaton New Release: 2 |
| 2026-12-31 16:00 | 3 | 46 | 0 | Atomaton Patrol: 44, Atomaton New Release: 2 |
| 2026-12-31 17:00 | 6 | 120 | 21 | Atomaton Patrol: 9, Atomaton Validate PR: 111 |

### Quotas by hour

Lowest `remaining` / `limit` GitHub returned in the hour. Jobs read it now and then, not after every call, so the real low can be lower. `unknown`: not read in that hour. A quota is shared by everything that uses its token, so figures of two repositories are not to be added.

| hour (UTC) | github.token core | github.token graphql | github.token search | github.token code_search | ATOMATON_UPDATE_TOKEN core | ATOMATON_UPDATE_TOKEN graphql |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-31 12:00 | 4993 / 5000 | 4996 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2026-12-31 13:00 | 4988 / 5000 | 4994 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2026-12-31 14:00 | 4992 / 5000 | 4998 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2026-12-31 15:00 | 4992 / 5000 | 4997 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2026-12-31 16:00 | 4991 / 5000 | 4997 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2026-12-31 17:00 | 4994 / 5000 | 4997 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |

### By run (latest 20)

| run | workflow / job | endpoint | calls | 304 | core.used Δ | graphql.used Δ |
| --- | --- | --- | --- | --- | --- | --- |
| **52962027537#1** |  |  | 2 | 0 |  |  |
| 52962027537 | Atomaton New Release / notify | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 52962027537 | Atomaton New Release / notify | `issue list` | 1 |  |  |  |
| **52965453489#1** |  |  | 24 | 0 | 3 | 2 |
| 52965453489 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 52965453489 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 52965453489 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 52965453489 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 1 |  |  |  |
| 52965453489 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 52965453489 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 52965453489 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 52965453489 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 52965453489 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 52965453489 | Atomaton Patrol / dashboard | `api graphql` | 5 |  |  |  |
| 52965453489 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **52969245394#1** |  |  | 20 | 0 | 4 | 1 |
| 52969245394 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 52969245394 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 52969245394 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 52969245394 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 52969245394 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 52969245394 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 52969245394 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 52969245394 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 2 |  |  |  |
| 52969245394 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 52969245394 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **52970055129#1** |  |  | 2 | 0 |  |  |
| 52970055129 | Atomaton New Release / notify | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 52970055129 | Atomaton New Release / notify | `issue list` | 1 |  |  |  |
| **52973566123#1** |  |  | 24 | 0 | 6 | 3 |
| 52973566123 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 52973566123 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 52973566123 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 52973566123 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 52973566123 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 52973566123 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 52973566123 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 52973566123 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 1 |  |  |  |
| 52973566123 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 52973566123 | Atomaton Patrol / dashboard | `api graphql` | 5 |  |  |  |
| 52973566123 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **52977851315#1** |  |  | 20 | 0 | 4 | 0 |
| 52977851315 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 52977851315 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 52977851315 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 52977851315 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 52977851315 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 52977851315 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 52977851315 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 52977851315 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 2 |  |  |  |
| 52977851315 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 52977851315 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **52978718036#1** |  |  | 2 | 0 |  |  |
| 52978718036 | Atomaton New Release / notify | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 52978718036 | Atomaton New Release / notify | `issue list` | 1 |  |  |  |
| **52982217937#1** |  |  | 24 | 0 | 5 | 1 |
| 52982217937 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 52982217937 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 52982217937 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 52982217937 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 52982217937 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 52982217937 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 52982217937 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 52982217937 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 1 |  |  |  |
| 52982217937 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 52982217937 | Atomaton Patrol / dashboard | `api graphql` | 5 |  |  |  |
| 52982217937 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **52986644736#1** |  |  | 19 | 0 | 5 | 0 |
| 52986644736 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 52986644736 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 52986644736 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 52986644736 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 52986644736 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 52986644736 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 52986644736 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 52986644736 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 1 |  |  |  |
| 52986644736 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 52986644736 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **52987445091#1** |  |  | 2 | 0 |  |  |
| 52987445091 | Atomaton New Release / notify | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 52987445091 | Atomaton New Release / notify | `issue list` | 1 |  |  |  |
| **52991127226#1** |  |  | 25 | 0 | 4 | 2 |
| 52991127226 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 52991127226 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 52991127226 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 52991127226 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 52991127226 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 52991127226 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 52991127226 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 52991127226 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 2 |  |  |  |
| 52991127226 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 52991127226 | Atomaton Patrol / dashboard | `api graphql` | 5 |  |  |  |
| 52991127226 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **52995568685#1** |  |  | 20 | 0 | 4 | 0 |
| 52995568685 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 52995568685 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 52995568685 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 52995568685 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 52995568685 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 52995568685 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| 52995568685 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 52995568685 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 52995568685 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 2 |  |  |  |
| 52995568685 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| **52996559578#1** |  |  | 2 | 0 |  |  |
| 52996559578 | Atomaton New Release / notify | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 52996559578 | Atomaton New Release / notify | `issue list` | 1 |  |  |  |
| **53000046330#1** |  |  | 24 | 0 | 3 | 2 |
| 53000046330 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53000046330 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53000046330 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53000046330 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 1 |  |  |  |
| 53000046330 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 53000046330 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53000046330 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53000046330 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53000046330 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53000046330 | Atomaton Patrol / dashboard | `api graphql` | 5 |  |  |  |
| 53000046330 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **53004519999#1** |  |  | 9 | 0 | 3 | 0 |
| 53004519999 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53004519999 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53004519999 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53004519999 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 1 |  |  |  |
| 53004519999 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 53004519999 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **53005355182#1** |  |  | 14 | 1 |  |  |
| 53005355182 | Atomaton Validate PR / validate | `release download` | 3 |  |  |  |
| 53005355182 | Atomaton Validate PR / validate | `api repos/:repo/commits/0e6ecb7c36c31eeb3c4b22a718029da35f3ee8b0/check-runs` | 2 |  |  |  |
| 53005355182 | Atomaton Validate PR / validate | `pr view` | 2 |  |  |  |
| 53005355182 | Atomaton Validate PR / validate | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 1 |  |  |  |
| 53005355182 | Atomaton Validate PR / validate | `api repos/:repo/check-runs` | 1 |  |  |  |
| 53005355182 | Atomaton Validate PR / validate | `api repos/:repo/compare/c424f99c4546765a90b1169cc8f48f2130863a74...0e6ecb7c36c31eeb3c4b22a718029da35f3ee8b0` | 1 |  |  |  |
| 53005355182 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 53005355182 | Atomaton Validate PR / validate | `issue list` | 1 |  |  |  |
| 53005355182 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
| 53005355182 | Atomaton Validate PR / validate | `workflow view` | 1 |  |  |  |
| **53005658293#1** |  |  | 28 | 7 |  |  |
| 53005658293 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n/comments` | 9 |  |  |  |
| 53005658293 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n` | 3 |  |  |  |
| 53005658293 | Atomaton Validate PR / validate | `pr view` | 3 |  |  |  |
| 53005658293 | Atomaton Validate PR / validate | `release download` | 3 |  |  |  |
| 53005658293 | Atomaton Validate PR / validate | `api repos/:repo/commits/0e6ecb7c36c31eeb3c4b22a718029da35f3ee8b0/check-runs` | 2 |  |  |  |
| 53005658293 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n` | 1 |  |  |  |
| 53005658293 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n/jobs` | 1 |  |  |  |
| 53005658293 | Atomaton Validate PR / validate | `api repos/:repo/check-runs/:n` | 1 |  |  |  |
| 53005658293 | Atomaton Validate PR / validate | `api repos/:repo/commits/0e6ecb7c36c31eeb3c4b22a718029da35f3ee8b0/statuses` | 1 |  |  |  |
| 53005658293 | Atomaton Validate PR / validate | `api repos/:repo/compare/c424f99c4546765a90b1169cc8f48f2130863a74...0e6ecb7c36c31eeb3c4b22a718029da35f3ee8b0` | 1 |  |  |  |
| 53005658293 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 53005658293 | Atomaton Validate PR / validate | `issue list` | 1 |  |  |  |
| 53005658293 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
| **53006192771#1** |  |  | 14 | 1 |  |  |
| 53006192771 | Atomaton Validate PR / validate | `release download` | 3 |  |  |  |
| 53006192771 | Atomaton Validate PR / validate | `api repos/:repo/commits/8fb4927e56057c960f9404aaaca3496f7e7a68eb/check-runs` | 2 |  |  |  |
| 53006192771 | Atomaton Validate PR / validate | `pr view` | 2 |  |  |  |
| 53006192771 | Atomaton Validate PR / validate | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 1 |  |  |  |
| 53006192771 | Atomaton Validate PR / validate | `api repos/:repo/check-runs` | 1 |  |  |  |
| 53006192771 | Atomaton Validate PR / validate | `api repos/:repo/compare/c424f99c4546765a90b1169cc8f48f2130863a74...8fb4927e56057c960f9404aaaca3496f7e7a68eb` | 1 |  |  |  |
| 53006192771 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 53006192771 | Atomaton Validate PR / validate | `issue list` | 1 |  |  |  |
| 53006192771 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
| 53006192771 | Atomaton Validate PR / validate | `workflow view` | 1 |  |  |  |
| **53006505898#1** |  |  | 29 | 6 |  |  |
| 53006505898 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n/comments` | 6 |  |  |  |
| 53006505898 | Atomaton Validate PR / validate | `run list` | 4 |  |  |  |
| 53006505898 | Atomaton Validate PR / validate | `api repos/:repo/commits/8fb4927e56057c960f9404aaaca3496f7e7a68eb/check-runs` | 3 |  |  |  |
| 53006505898 | Atomaton Validate PR / validate | `pr view` | 3 |  |  |  |
| 53006505898 | Atomaton Validate PR / validate | `release download` | 3 |  |  |  |
| 53006505898 | Atomaton Validate PR / validate | `api repos/:repo/check-runs/:n` | 2 |  |  |  |
| 53006505898 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n` | 2 |  |  |  |
| 53006505898 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n` | 1 |  |  |  |
| 53006505898 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n/jobs` | 1 |  |  |  |
| 53006505898 | Atomaton Validate PR / validate | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 1 |  |  |  |
| 53006505898 | Atomaton Validate PR / validate | `api repos/:repo/compare/c424f99c4546765a90b1169cc8f48f2130863a74...8fb4927e56057c960f9404aaaca3496f7e7a68eb` | 1 |  |  |  |
| 53006505898 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 53006505898 | Atomaton Validate PR / validate | `issue list` | 1 |  |  |  |
| **53006636590#1** |  |  | 26 | 6 |  |  |
| 53006636590 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n/comments` | 6 |  |  |  |
| 53006636590 | Atomaton Validate PR / validate | `run list` | 4 |  |  |  |
| 53006636590 | Atomaton Validate PR / validate | `pr view` | 3 |  |  |  |
| 53006636590 | Atomaton Validate PR / validate | `release download` | 3 |  |  |  |
| 53006636590 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n` | 2 |  |  |  |
| 53006636590 | Atomaton Validate PR / validate | `api repos/:repo/commits/8fb4927e56057c960f9404aaaca3496f7e7a68eb/check-runs` | 2 |  |  |  |
| 53006636590 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n` | 2 |  |  |  |
| 53006636590 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n/jobs` | 1 |  |  |  |
| 53006636590 | Atomaton Validate PR / validate | `api repos/:repo/compare/c424f99c4546765a90b1169cc8f48f2130863a74...8fb4927e56057c960f9404aaaca3496f7e7a68eb` | 1 |  |  |  |
| 53006636590 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 53006636590 | Atomaton Validate PR / validate | `issue list` | 1 |  |  |  |
