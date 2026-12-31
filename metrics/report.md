# Agent metrics

Read from the sessions stored on this branch. Nothing here is recorded specially: every number is something the agents already wrote down while working.

Generated 2026-12-31.

A session appears in a dated window only if it recorded when its runs ended. Sessions from before run recording existed are counted under All time alone, so the dated windows are thinner than the project was — that gap closes as new sessions arrive, not by anything changing here.

## Runs

| window | runs | gave up | median seconds | longest | median round trips | median seconds each |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Last 7 days | 23 | 4.3% | 37 | 194 | 4 | 9.0 |
| Last 30 days | 47 | 2.1% | 29 | 391 | 4 | 7.5 |
| Last year | 57 | 3.5% | 36 | 3,201 | 5 | 7.7 |
| All time | 57 | 3.5% | 36 | 3,201 | 5 | 7.7 |

**Gave up** is every ending that is not `completed` — a ceiling reached, a person asking, a provider hanging up, a loop cut short. Each one is a mechanism deciding the run should not continue, which is worth watching whether or not it was right.

What is left over is not the same as work delivered. `completed` is the core saying its own loop ended rather than being stopped — it says nothing about whether the run produced a report. **Ran to an end without a report**, in each window below, is that question asked separately.

| ended because | runs |
| --- | ---: |
| `completed` | 55 |
| `stopped` | 2 |

## Last 7 days

14 sessions.

**Ran to an end without a report:** 6 of 13 sessions whose last run the core recorded as `completed` — 46.2%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**3,006,752 tokens** over 5 runs that reported them, **98.8% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**72.4% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 375,111 | 1,383,298 | 1,383,298 | 1,383,298 | 3,006,752 |
| messages per session | 28 | 44 | 77 | 77 | 403 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 6 | 42.9% |
| `atomaton` | 4 | 28.6% |
| `engineer` | 4 | 28.6% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 31 | 0 | 0 | 0% |
| `bash` | 18 | 1 | 0 | 5.6% |
| `grep` | 9 | 0 | 0 | 0% |
| `load_skill` | 8 | 0 | 0 | 0% |
| `fetch` | 7 | 0 | 0 | 0% |
| `get_pr` | 7 | 0 | 0 | 0% |
| `check_merge_readiness` | 6 | 0 | 0 | 0% |
| `get_issue_comments` | 6 | 0 | 0 | 0% |
| `launch_sub_agent` | 6 | 0 | 0 | 0% |
| `commit_and_push` | 4 | 0 | 0 | 0% |
| `create_pr` | 4 | 0 | 0 | 0% |
| `create_sub_issue` | 4 | 0 | 0 | 0% |
| `get_issue` | 4 | 0 | 0 | 0% |
| `get_pr_reviews` | 4 | 0 | 0 | 0% |
| `search_issues` | 4 | 0 | 0 | 0% |
| `merge_pr` | 3 | 0 | 0 | 0% |
| `request_close_issue` | 3 | 0 | 0 | 0% |
| `delegate` | 2 | 0 | 0 | 0% |
| `get_check_runs` | 2 | 0 | 0 | 0% |
| `get_issue_family` | 2 | 0 | 0 | 0% |
| `list_prs` | 2 | 0 | 0 | 0% |
| `return_to_parent` | 2 | 0 | 0 | 0% |
| `write` | 2 | 0 | 0 | 0% |
| `get_pr_diff` | 1 | 0 | 0 | 0% |
| `glob` | 1 | 0 | 0 | 0% |
| `list` | 1 | 0 | 0 | 0% |
| `list_issues` | 1 | 0 | 0 | 0% |
| `merge_base_into_branch` | 1 | 0 | 0 | 0% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 15 | 83.3% |
| `edit` | 3 | 16.7% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 8 | 100% |

## Last 30 days

34 sessions.

**Ran to an end without a report:** 9 of 33 sessions whose last run the core recorded as `completed` — 27.3%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**9,724,128 tokens** over 21 runs that reported them, **98.3% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**84.2% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 218,757 | 1,297,961 | 1,490,172 | 1,490,172 | 9,724,128 |
| messages per session | 21 | 60 | 84 | 84 | 934 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 15 | 44.1% |
| `atomaton` | 10 | 29.4% |
| `engineer` | 8 | 23.5% |
| `architect` | 1 | 2.9% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 90 | 0 | 0 | 0% |
| `grep` | 53 | 0 | 0 | 0% |
| `bash` | 52 | 2 | 2 | 3.8% |
| `list` | 20 | 0 | 0 | 0% |
| `fetch` | 18 | 1 | 0 | 5.6% |
| `get_pr` | 16 | 0 | 0 | 0% |
| `check_merge_readiness` | 15 | 0 | 0 | 0% |
| `get_issue_comments` | 12 | 0 | 0 | 0% |
| `load_skill` | 12 | 0 | 0 | 0% |
| `commit_and_push` | 11 | 0 | 0 | 0% |
| `get_issue` | 9 | 0 | 0 | 0% |
| `create_pr` | 8 | 1 | 0 | 12.5% |
| `get_pr_reviews` | 8 | 0 | 0 | 0% |
| `get_check_runs` | 7 | 0 | 0 | 0% |
| `request_close_issue` | 7 | 0 | 0 | 0% |
| `get_pr_diff` | 6 | 0 | 0 | 0% |
| `launch_sub_agent` | 6 | 0 | 0 | 0% |
| `merge_pr` | 6 | 0 | 0 | 0% |
| `create_sub_issue` | 4 | 0 | 0 | 0% |
| `glob` | 4 | 0 | 0 | 0% |
| `list_pr_review_comments` | 4 | 0 | 0 | 0% |
| `list_prs` | 4 | 0 | 0 | 0% |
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

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 45 | 86.5% |
| `edit` | 6 | 11.5% |
| `search` | 1 | 1.9% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 11 | 91.7% |
| `web-search` | 1 | 8.3% |

## Last year

40 sessions.

**Ran to an end without a report:** 9 of 38 sessions whose last run the core recorded as `completed` — 23.7%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**14,396,351 tokens** over 27 runs that reported them, **98.2% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**84.6% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 353,028 | 1,297,961 | 1,490,172 | 1,490,172 | 14,396,351 |
| messages per session | 24 | 67 | 99 | 99 | 1,326 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 18 | 45% |
| `atomaton` | 13 | 32.5% |
| `engineer` | 8 | 20% |
| `architect` | 1 | 2.5% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 145 | 0 | 0 | 0% |
| `bash` | 102 | 6 | 8 | 5.9% |
| `grep` | 82 | 0 | 0 | 0% |
| `fetch` | 35 | 2 | 0 | 5.7% |
| `list` | 32 | 0 | 0 | 0% |
| `get_pr` | 21 | 0 | 0 | 0% |
| `check_merge_readiness` | 19 | 0 | 0 | 0% |
| `commit_and_push` | 17 | 1 | 0 | 5.9% |
| `get_issue_comments` | 17 | 0 | 0 | 0% |
| `load_skill` | 16 | 0 | 0 | 0% |
| `get_pr_reviews` | 11 | 0 | 0 | 0% |
| `create_pr` | 10 | 1 | 0 | 10% |
| `get_check_runs` | 10 | 0 | 0 | 0% |
| `get_issue` | 9 | 0 | 0 | 0% |
| `edit` | 8 | 0 | 0 | 0% |
| `request_close_issue` | 8 | 0 | 0 | 0% |
| `get_pr_diff` | 7 | 0 | 0 | 0% |
| `glob` | 6 | 0 | 0 | 0% |
| `launch_sub_agent` | 6 | 0 | 0 | 0% |
| `merge_pr` | 6 | 0 | 0 | 0% |
| `get_branch` | 5 | 0 | 0 | 0% |
| `list_pr_review_comments` | 5 | 0 | 0 | 0% |
| `list_prs` | 5 | 0 | 0 | 0% |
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

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 78 | 76.5% |
| `edit` | 8 | 7.8% |
| `search` | 8 | 7.8% |
| `open` | 4 | 3.9% |
| `verify` | 4 | 3.9% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 15 | 93.8% |
| `web-search` | 1 | 6.3% |

## All time

43 sessions.

**Ran to an end without a report:** 9 of 38 sessions whose last run the core recorded as `completed` — 23.7%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

Neither figure covers 3 sessions with no run record at all — without one, neither question can be asked. Everything from before atoma recorded its runs is in there.

**14,396,351 tokens** over 27 runs that reported them, **98.2% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**84.6% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 353,028 | 1,297,961 | 1,490,172 | 1,490,172 | 14,396,351 |
| messages per session | 23 | 66 | 99 | 99 | 1,341 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 21 | 48.8% |
| `atomaton` | 13 | 30.2% |
| `engineer` | 8 | 18.6% |
| `architect` | 1 | 2.3% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 145 | 0 | 0 | 0% |
| `bash` | 102 | 6 | 8 | 5.9% |
| `grep` | 82 | 0 | 0 | 0% |
| `fetch` | 35 | 2 | 0 | 5.7% |
| `list` | 32 | 0 | 0 | 0% |
| `get_pr` | 21 | 0 | 0 | 0% |
| `check_merge_readiness` | 19 | 0 | 0 | 0% |
| `commit_and_push` | 17 | 1 | 0 | 5.9% |
| `get_issue_comments` | 17 | 0 | 0 | 0% |
| `load_skill` | 16 | 0 | 0 | 0% |
| `get_pr_reviews` | 11 | 0 | 0 | 0% |
| `create_pr` | 10 | 1 | 0 | 10% |
| `get_check_runs` | 10 | 0 | 0 | 0% |
| `get_issue` | 9 | 0 | 0 | 0% |
| `edit` | 8 | 0 | 0 | 0% |
| `request_close_issue` | 8 | 0 | 0 | 0% |
| `get_pr_diff` | 7 | 0 | 0 | 0% |
| `glob` | 6 | 0 | 0 | 0% |
| `launch_sub_agent` | 6 | 0 | 0 | 0% |
| `merge_pr` | 6 | 0 | 0 | 0% |
| `get_branch` | 5 | 0 | 0 | 0% |
| `list_pr_review_comments` | 5 | 0 | 0 | 0% |
| `list_prs` | 5 | 0 | 0 | 0% |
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

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 78 | 76.5% |
| `edit` | 8 | 7.8% |
| `search` | 8 | 7.8% |
| `open` | 4 | 3.9% |
| `verify` | 4 | 3.9% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 15 | 93.8% |
| `web-search` | 1 | 6.3% |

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
| `atomaton-github-mcp/return_to_parent` | 2 | 103 | 51.5 | `api graphql` 56, `api repos/:repo/issues/:n/comments` 26, `api repos/:repo/issues/:n` 12, `issue comment` 4, `issue close` 2, `workflow run` 2, `api repos/:repo/collaborators/yuma-seno/permission` 1 |
| `atomaton-github-mcp/merge_pr` | 2 | 90 | 45.0 | `api graphql` 24, `api repos/:repo/issues/:n/comments` 23, `api repos/:repo/issues/:n` 19, `api repos/:repo/actions/runs` 2, `api repos/:repo/actions/workflows/atomaton-check.yml/runs` 2, `api repos/:repo/collaborators/yuma-seno/permission` 2, `api repos/:repo/pulls` 2, `api repos/:repo/pulls/:n/files` 2, `pr merge` 2, `pr view` 2, `workflow run` 2, `api repos/:repo/commits/8b2194c9711e3f7e0d926473d96e64de3e08878c/check-runs` 1, `api repos/:repo/commits/917ed6e07fd13c5abdccd93eaec7a1b3463b205e/check-runs` 1, `api repos/:repo/compare/atomaton/issue-113...917ed6e07fd13c5abdccd93eaec7a1b3463b205e` 1, `api repos/:repo/compare/main...8b2194c9711e3f7e0d926473d96e64de3e08878c` 1, `api repos/:repo/git/refs/heads/atomaton/issue-113` 1, `api repos/:repo/git/refs/heads/atomaton/issue-114` 1, `api repos/:repo/rules/branches/atomaton/issue-113` 1, `api repos/:repo/rules/branches/main` 1 |
| `atomaton-github-mcp/create_pr` | 2 | 60 | 30.0 | `api graphql` 17, `api repos/:repo/issues/:n/comments` 14, `api repos/:repo/issues/:n` 12, `api repos/:repo/collaborators` 2, `api repos/:repo/issues/comments/:n` 2, `api repos/:repo/pulls/:n/files` 2, `issue comment` 2, `pr create` 2, `run list` 2, `workflow run` 2, `api repos/:repo/collaborators/yuma-seno/permission` 1, `api repos/:repo/git/matching-refs/heads/atomaton/issue-113` 1, `api repos/:repo/pulls` 1 |
| `atomaton-github-mcp/request_close_issue` | 2 | 55 | 27.5 | `api graphql` 23, `api repos/:repo/issues/:n/comments` 12, `api repos/:repo/issues/:n` 9, `issue comment` 3, `api repos/:repo/collaborators/yuma-seno/permission` 2, `issue view` 2, `api repos/:repo/git/matching-refs/heads/atomaton/issue-113` 1, `api repos/:repo/git/matching-refs/heads/atomaton/issue-114` 1, `issue close` 1, `workflow run` 1 |
| `atomaton-github-mcp/create_sub_issue` | 4 | 52 | 13.0 | `api graphql` 16, `api repos/:repo/issues/:n` 8, `api repos/:repo/issues/:n/comments` 8, `api repos/:repo/collaborators` 4, `api repos/:repo/collaborators/yuma-seno/permission` 4, `issue create` 4, `issue list` 4, `label create` 4 |
| `atomaton-github-mcp/commit_and_push` | 3 | 37 | 12.3 | `api graphql` 12, `api repos/:repo/issues/:n/comments` 5, `api repos/:repo/issues/:n` 4, `pr list` 3, `api repos/:repo/collaborators/yuma-seno/permission` 2, `api repos/:repo/git/refs` 2, `api repos/:repo/pulls` 2, `api repos/:repo/git/matching-refs/heads/atomaton/issue-113` 1, `api repos/:repo/git/matching-refs/heads/atomaton/issue-114` 1, `api repos/:repo/git/matching-refs/heads/atomaton/issue-121` 1, `api repos/:repo/git/matching-refs/heads/atomaton/issue-122` 1, `api repos/:repo/pulls/:n/files` 1, `run list` 1, `workflow run` 1 |
| `atomaton-github-mcp/check_merge_readiness` | 3 | 27 | 9.0 | `api graphql` 3, `api repos/:repo/actions/runs` 3, `api repos/:repo/actions/workflows/atomaton-check.yml/runs` 3, `api repos/:repo/issues/:n/comments` 3, `api repos/:repo/pulls/:n/files` 3, `pr view` 3, `api repos/:repo/rules/branches/main` 2, `api repos/:repo/commits/8b2194c9711e3f7e0d926473d96e64de3e08878c/check-runs` 1, `api repos/:repo/commits/917ed6e07fd13c5abdccd93eaec7a1b3463b205e/check-runs` 1, `api repos/:repo/commits/9a4866d24357e29f9d27dac750efb9f32bdb577b/check-runs` 1, `api repos/:repo/compare/atomaton/issue-113...917ed6e07fd13c5abdccd93eaec7a1b3463b205e` 1, `api repos/:repo/compare/main...8b2194c9711e3f7e0d926473d96e64de3e08878c` 1, `api repos/:repo/compare/main...9a4866d24357e29f9d27dac750efb9f32bdb577b` 1, `api repos/:repo/rules/branches/atomaton/issue-113` 1 |
| `atomaton-github-mcp/get_issue_comments` | 6 | 23 | 3.8 | `api graphql` 17, `issue view` 6 |
| `atomaton-github-mcp/get_issue` | 4 | 17 | 4.3 | `api graphql` 13, `issue view` 4 |
| `atomaton-search-mcp/search_issues` | 4 | 15 | 3.8 | `api repos/:repo/issues` 7, `api repos/:repo/issues/:n/comments` 3, `api repos/:repo/issues/comments` 3, `api rate_limit` 2 |
| `atomaton-github-mcp/merge_base_into_branch` | 1 | 6 | 6.0 | `api graphql` 3, `api repos/:repo/collaborators/yuma-seno/permission` 1, `api repos/:repo/issues/:n` 1, `api repos/:repo/issues/:n/comments` 1 |
| `atomaton-github-mcp/get_pr` | 5 | 5 | 1.0 | `pr view` 5 |
| `atomaton-github-mcp/get_pr_reviews` | 3 | 3 | 1.0 | `pr view` 3 |
| `atomaton-github-mcp/list_prs` | 1 | 2 | 2.0 | `api graphql` 1, `pr list` 1 |
| `atomaton-github-mcp/get_check_runs` | 1 | 1 | 1.0 | `api repos/:repo/commits/9a4866d24357e29f9d27dac750efb9f32bdb577b/check-runs` 1 |
| `atomaton-github-mcp/get_pr_diff` | 1 | 1 | 1.0 | `api repos/:repo/pulls/:n` 1 |
| `atomaton-github-mcp/list_issues` | 1 | 1 | 1.0 | `issue list` 1 |
| `atomaton-files-mcp/read` | 92 | 0 | 0.0 |  |
| `atomaton-files-mcp/read@untrusted` | 41 | 0 | 0.0 |  |
| `atomaton-shell-mcp/bash@untrusted` | 17 | 0 | 0.0 |  |
| `atomaton-files-mcp/grep@untrusted` | 9 | 0 | 0.0 |  |
| `atomaton-files-mcp/list@untrusted` | 7 | 0 | 0.0 |  |
| `atomaton-files-mcp/edit@untrusted` | 5 | 0 | 0.0 |  |
| `atomaton-files-mcp/grep` | 4 | 0 | 0.0 |  |
| `atomaton-web-mcp/fetch` | 3 | 0 | 0.0 |  |
| `atomaton-delegate-mcp/delegate` | 2 | 0 | 0.0 |  |
| `atomaton-github-mcp/get_issue_family` | 2 | 0 | 0.0 |  |
| `atomaton-delegate-mcp/delegate_large` | 1 | 0 | 0.0 |  |
| `atomaton-files-mcp/glob` | 1 | 0 | 0.0 |  |
| `atomaton-files-mcp/glob@untrusted` | 1 | 0 | 0.0 |  |
| `atomaton-files-mcp/write` | 1 | 0 | 0.0 |  |
| `atomaton-files-mcp/write@untrusted` | 1 | 0 | 0.0 |  |

### Last hour, all runs

| workflow | endpoint | calls |
| --- | --- | --- |
| **Atomaton Manual Comment** | (all) | 624 |
| Atomaton Manual Comment | `api graphql` | 167 |
| Atomaton Manual Comment | `api repos/:repo/issues/:n/comments` | 148 |
| Atomaton Manual Comment | `api repos/:repo/issues/:n` | 97 |
| Atomaton Manual Comment | `run list` | 59 |
| Atomaton Manual Comment | `api repos/:repo/collaborators/yuma-seno/permission` | 46 |
| Atomaton Manual Comment | `api repos/:repo/issues/comments/:n` | 22 |
| Atomaton Manual Comment | `label create` | 11 |
| Atomaton Manual Comment | `pr list` | 11 |
| Atomaton Manual Comment | `api repos/:repo/actions/runs/:n` | 10 |
| Atomaton Manual Comment | `issue comment` | 10 |
| Atomaton Manual Comment | `api rate_limit` | 6 |
| Atomaton Manual Comment | `api repos/:repo/collaborators` | 6 |
| Atomaton Manual Comment | `api repos/:repo/issues/:n/labels` | 5 |
| Atomaton Manual Comment | `workflow run` | 4 |
| Atomaton Manual Comment | `issue create` | 3 |
| Atomaton Manual Comment | `issue edit` | 3 |
| Atomaton Manual Comment | `issue list` | 3 |
| Atomaton Manual Comment | `api repos/:repo/issues/:n/labels/atomaton%2Fin-progress` | 2 |
| Atomaton Manual Comment | `issue view` | 2 |
| Atomaton Manual Comment | `api repos/:repo/git/matching-refs/heads/atomaton/issue-117` | 1 |
| Atomaton Manual Comment | `api repos/:repo/git/matching-refs/heads/atomaton/issue-119` | 1 |
| Atomaton Manual Comment | `api repos/:repo/git/matching-refs/heads/atomaton/issue-121` | 1 |
| Atomaton Manual Comment | `api repos/:repo/git/ref/heads/atomaton/issue-117` | 1 |
| Atomaton Manual Comment | `api repos/:repo/git/ref/heads/atomaton/issue-119` | 1 |
| Atomaton Manual Comment | `api repos/:repo/git/ref/heads/atomaton/issue-121` | 1 |
| Atomaton Manual Comment | `api repos/:repo/issues/:n/labels/atomaton%2Fwaiting-for-person` | 1 |
| Atomaton Manual Comment | `issue close` | 1 |
| Atomaton Manual Comment | `run cancel` | 1 |
| **Atomaton Runner** | (all) | 557 |
| Atomaton Runner | `api graphql` | 213 |
| Atomaton Runner | `api repos/:repo/issues/:n/comments` | 112 |
| Atomaton Runner | `api repos/:repo/issues/:n` | 94 |
| Atomaton Runner | `run list` | 44 |
| Atomaton Runner | `api repos/:repo/collaborators/yuma-seno/permission` | 19 |
| Atomaton Runner | `api rate_limit` | 10 |
| Atomaton Runner | `api repos/:repo/issues/comments/:n` | 10 |
| Atomaton Runner | `api repos/:repo/collaborators` | 6 |
| Atomaton Runner | `api repos/:repo/pulls` | 6 |
| Atomaton Runner | `pr list` | 6 |
| Atomaton Runner | `issue comment` | 5 |
| Atomaton Runner | `api repos/:repo/actions/runs/:n` | 3 |
| Atomaton Runner | `api repos/:repo/git/matching-refs/heads/atomaton/issue-121` | 3 |
| Atomaton Runner | `api repos/:repo/issues/:n/labels` | 3 |
| Atomaton Runner | `issue view` | 3 |
| Atomaton Runner | `label create` | 3 |
| Atomaton Runner | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 2 |
| Atomaton Runner | `api repos/:repo/git/matching-refs/heads/atomaton/issue-119` | 2 |
| Atomaton Runner | `api repos/:repo/git/matching-refs/heads/atomaton/issue-120` | 2 |
| Atomaton Runner | `api repos/:repo/git/matching-refs/heads/atomaton/issue-122` | 2 |
| Atomaton Runner | `workflow run` | 2 |
| Atomaton Runner | `api repos/:repo/git/matching-refs/heads/atomaton/issue-117` | 1 |
| Atomaton Runner | `api repos/:repo/git/matching-refs/heads/atomaton/issue-118` | 1 |
| Atomaton Runner | `api repos/:repo/git/ref/heads/atomaton/issue-121` | 1 |
| Atomaton Runner | `api repos/:repo/git/refs` | 1 |
| Atomaton Runner | `api repos/:repo/issues/:n/labels/atomaton%2Fin-progress` | 1 |
| Atomaton Runner | `issue close` | 1 |
| Atomaton Runner | `workflow view` | 1 |
| **Atomaton Sub-Issue Closed** | (all) | 162 |
| Atomaton Sub-Issue Closed | `api graphql` | 70 |
| Atomaton Sub-Issue Closed | `api repos/:repo/issues/:n/comments` | 32 |
| Atomaton Sub-Issue Closed | `api repos/:repo/issues/:n` | 28 |
| Atomaton Sub-Issue Closed | `api repos/:repo/collaborators/yuma-seno/permission` | 10 |
| Atomaton Sub-Issue Closed | `pr list` | 10 |
| Atomaton Sub-Issue Closed | `api repos/:repo/issues/:n/labels/atomaton%2Fin-progress` | 2 |
| Atomaton Sub-Issue Closed | `api repos/:repo/issues/:n/labels/atomaton%2Fwaiting-for-person` | 2 |
| Atomaton Sub-Issue Closed | `api repos/:repo/issues/comments/:n` | 2 |
| Atomaton Sub-Issue Closed | `issue comment` | 2 |
| Atomaton Sub-Issue Closed | `api repos/:repo/git/matching-refs/heads/atomaton/issue-113` | 1 |
| Atomaton Sub-Issue Closed | `api repos/:repo/git/matching-refs/heads/atomaton/issue-117` | 1 |
| Atomaton Sub-Issue Closed | `api repos/:repo/git/matching-refs/heads/atomaton/issue-119` | 1 |
| Atomaton Sub-Issue Closed | `api repos/:repo/git/matching-refs/heads/atomaton/issue-120` | 1 |
| **Atomaton Validate PR** | (all) | 98 |
| Atomaton Validate PR | `api repos/:repo/issues/:n/comments` | 19 |
| Atomaton Validate PR | `api graphql` | 18 |
| Atomaton Validate PR | `run list` | 16 |
| Atomaton Validate PR | `api repos/:repo/issues/:n` | 9 |
| Atomaton Validate PR | `pr view` | 6 |
| Atomaton Validate PR | `api repos/:repo/commits/0a4ff17a1a313cec81656042dfa0b88ed790c061/check-runs` | 4 |
| Atomaton Validate PR | `api repos/:repo/commits/f76ae53a60cb2030587b26e9162907aa2f8e0473/check-runs` | 4 |
| Atomaton Validate PR | `workflow run` | 4 |
| Atomaton Validate PR | `api repos/:repo/actions/runs/:n` | 2 |
| Atomaton Validate PR | `api repos/:repo/actions/runs/:n/jobs` | 2 |
| Atomaton Validate PR | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 2 |
| Atomaton Validate PR | `api repos/:repo/check-runs` | 2 |
| Atomaton Validate PR | `api repos/:repo/check-runs/:n` | 2 |
| Atomaton Validate PR | `api repos/:repo/collaborators/yuma-seno/permission` | 2 |
| Atomaton Validate PR | `api repos/:repo/rules/branches/atomaton/issue-121` | 2 |
| Atomaton Validate PR | `api repos/:repo/rules/branches/main` | 2 |
| Atomaton Validate PR | `workflow view` | 2 |
| **Atomaton Patrol** | (all) | 64 |
| Atomaton Patrol | `api repos/:repo/actions/artifacts/:n/zip` | 19 |
| Atomaton Patrol | `api rate_limit` | 11 |
| Atomaton Patrol | `api graphql` | 8 |
| Atomaton Patrol | `api repos/:repo/issues/:n/comments` | 5 |
| Atomaton Patrol | `api repos/:repo/actions/artifacts` | 4 |
| Atomaton Patrol | `api repos/:repo/issues` | 4 |
| Atomaton Patrol | `run list` | 4 |
| Atomaton Patrol | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 2 |
| Atomaton Patrol | `api repos/:repo/issues/comments` | 2 |
| Atomaton Patrol | `issue list` | 2 |
| Atomaton Patrol | `api repos/:repo/actions/runs` | 1 |
| Atomaton Patrol | `api repos/:repo/collaborators/yuma-seno/permission` | 1 |
| Atomaton Patrol | `api repos/:repo/issues/:n` | 1 |
| **Atomaton Check** | (all) | 55 |
| Atomaton Check | `api graphql` | 19 |
| Atomaton Check | `api repos/:repo/issues/:n/comments` | 14 |
| Atomaton Check | `api repos/:repo/issues/:n` | 12 |
| Atomaton Check | `issue comment` | 2 |
| Atomaton Check | `api repos/:repo/collaborators/yuma-seno/permission` | 1 |
| Atomaton Check | `api repos/:repo/commits/:sha/branches-where-head` | 1 |
| Atomaton Check | `api repos/:repo/commits/c424f99c4546765a90b1169cc8f48f2130863a74/check-runs` | 1 |
| Atomaton Check | `api repos/:repo/git/ref/heads/atomaton/issue-121` | 1 |
| Atomaton Check | `issue edit` | 1 |
| Atomaton Check | `issue reopen` | 1 |
| Atomaton Check | `label create` | 1 |
| Atomaton Check | `workflow run` | 1 |
| **Atomaton Entry** | (all) | 3 |
| Atomaton Entry | `api repos/:repo/issues/:n` | 3 |

Total: 1563 calls.

### By hour

| hour (UTC) | runs | calls | 304 | by workflow |
| --- | --- | --- | --- | --- |
| 2026-12-31 04:00 | 3 | 47 | 0 | Atomaton Patrol: 45, Atomaton New Release: 2 |
| 2026-12-31 05:00 | 3 | 45 | 0 | Atomaton Patrol: 43, Atomaton New Release: 2 |
| 2026-12-31 06:00 | 10 | 156 | 7 | Atomaton Patrol: 56, Atomaton Validate PR: 57, Atomaton PR Closed: 13, Atomaton Check: 7, Atomaton Deploy Entry: 0, Atomaton Update: 19, Atomaton New Release: 4 |
| 2026-12-31 07:00 | 17 | 1137 | 184 | Atomaton Patrol: 44, Atomaton New Release: 2, Atomaton Entry: 1, Atomaton Manual Comment: 141, Atomaton Validate PR: 98, Atomaton Check: 32, Atomaton Runner: 819 |
| 2026-12-31 08:00 | 28 | 1756 | 356 | Atomaton Patrol: 157, Atomaton Runner: 806, Atomaton New Release: 2, Atomaton Entry: 3, Atomaton Manual Comment: 624, Atomaton Sub-Issue Closed: 162, Atomaton Check: 2 |
| 2026-12-31 09:00 | 6 | 174 | 33 | Atomaton Check: 53, Atomaton Patrol: 23, Atomaton Validate PR: 98 |

### Quotas by hour

Lowest `remaining` / `limit` GitHub returned in the hour. Jobs read it now and then, not after every call, so the real low can be lower. `unknown`: not read in that hour. A quota is shared by everything that uses its token, so figures of two repositories are not to be added.

| hour (UTC) | github.token core | github.token graphql | github.token search | github.token code_search | ATOMATON_UPDATE_TOKEN core | ATOMATON_UPDATE_TOKEN graphql |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-31 04:00 | 4986 / 5000 | 4994 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2026-12-31 05:00 | 4993 / 5000 | 4997 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2026-12-31 06:00 | 4940 / 5000 | 4986 / 5000 | 30 / 30 | 10 / 10 | 4980 / 5000 | 4932 / 5000 |
| 2026-12-31 07:00 | 4855 / 5000 | 4843 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2026-12-31 08:00 | 4759 / 5000 | 4786 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2026-12-31 09:00 | 4767 / 5000 | 4767 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |

### By run (latest 20)

| run | workflow / job | endpoint | calls | 304 | core.used Δ | graphql.used Δ |
| --- | --- | --- | --- | --- | --- | --- |
| **52933508613#1** |  |  | 60 | 24 |  |  |
| 52933508613 | Atomaton Manual Comment / parse | `api graphql` | 21 |  |  |  |
| 52933508613 | Atomaton Manual Comment / parse | `api repos/:repo/issues/:n/comments` | 21 |  |  |  |
| 52933508613 | Atomaton Manual Comment / parse | `api repos/:repo/issues/:n` | 10 |  |  |  |
| 52933508613 | Atomaton Manual Comment / parse | `api repos/:repo/collaborators/yuma-seno/permission` | 3 |  |  |  |
| 52933508613 | Atomaton Manual Comment / parse | `pr list` | 2 |  |  |  |
| 52933508613 | Atomaton Manual Comment / parse | `api repos/:repo/issues/comments/:n` | 1 |  |  |  |
| 52933508613 | Atomaton Manual Comment / parse | `issue comment` | 1 |  |  |  |
| 52933508613 | Atomaton Manual Comment / parse | `workflow run` | 1 |  |  |  |
| **52933871792#1** |  |  | 48 | 4 |  |  |
| 52933871792 | Atomaton Sub-Issue Closed / branch-guard | `api graphql` | 1 |  |  |  |
| 52933871792 | Atomaton Sub-Issue Closed / branch-guard | `api repos/:repo/collaborators/yuma-seno/permission` | 1 |  |  |  |
| 52933871792 | Atomaton Sub-Issue Closed / branch-guard | `api repos/:repo/git/matching-refs/heads/atomaton/issue-119` | 1 |  |  |  |
| 52933871792 | Atomaton Sub-Issue Closed / branch-guard | `api repos/:repo/issues/:n` | 1 |  |  |  |
| 52933871792 | Atomaton Sub-Issue Closed / branch-guard | `api repos/:repo/issues/:n/comments` | 1 |  |  |  |
| 52933871792 | Atomaton Sub-Issue Closed / prune | `api graphql` | 1 |  |  |  |
| 52933871792 | Atomaton Sub-Issue Closed / check | `api graphql` | 1 |  |  |  |
| 52933871792 | Atomaton Sub-Issue Closed / strip-turn-labels | `api repos/:repo/issues/:n` | 2 |  |  |  |
| 52933871792 | Atomaton Sub-Issue Closed / strip-turn-labels | `api repos/:repo/issues/:n/labels/atomaton%2Fin-progress` | 1 |  |  |  |
| 52933871792 | Atomaton Sub-Issue Closed / stop-run | `api graphql` | 17 |  |  |  |
| 52933871792 | Atomaton Sub-Issue Closed / stop-run | `api repos/:repo/issues/:n/comments` | 6 |  |  |  |
| 52933871792 | Atomaton Sub-Issue Closed / stop-run | `api repos/:repo/issues/:n` | 4 |  |  |  |
| 52933871792 | Atomaton Sub-Issue Closed / stop-run | `pr list` | 4 |  |  |  |
| 52933871792 | Atomaton Sub-Issue Closed / stop-run | `api repos/:repo/collaborators/yuma-seno/permission` | 1 |  |  |  |
| 52933871792 | Atomaton Sub-Issue Closed / stop-run | `api repos/:repo/issues/comments/:n` | 1 |  |  |  |
| 52933871792 | Atomaton Sub-Issue Closed / stop-run | `issue comment` | 1 |  |  |  |
| 52933871792 | Atomaton Sub-Issue Closed / resume-waiting | `api repos/:repo/issues/:n` | 1 |  |  |  |
| 52933871792 | Atomaton Sub-Issue Closed / resume-waiting | `api repos/:repo/issues/:n/comments` | 1 |  |  |  |
| 52933871792 | Atomaton Sub-Issue Closed / dashboard | `api graphql` | 2 |  |  |  |
| **52933876849#1** |  |  | 54 | 7 |  |  |
| 52933876849 | Atomaton Sub-Issue Closed / branch-guard | `api graphql` | 3 |  |  |  |
| 52933876849 | Atomaton Sub-Issue Closed / branch-guard | `api repos/:repo/issues/:n` | 2 |  |  |  |
| 52933876849 | Atomaton Sub-Issue Closed / branch-guard | `api repos/:repo/issues/:n/comments` | 2 |  |  |  |
| 52933876849 | Atomaton Sub-Issue Closed / branch-guard | `api repos/:repo/collaborators/yuma-seno/permission` | 1 |  |  |  |
| 52933876849 | Atomaton Sub-Issue Closed / branch-guard | `api repos/:repo/git/matching-refs/heads/atomaton/issue-120` | 1 |  |  |  |
| 52933876849 | Atomaton Sub-Issue Closed / dashboard | `api graphql` | 3 |  |  |  |
| 52933876849 | Atomaton Sub-Issue Closed / prune | `api graphql` | 1 |  |  |  |
| 52933876849 | Atomaton Sub-Issue Closed / check | `api graphql` | 2 |  |  |  |
| 52933876849 | Atomaton Sub-Issue Closed / stop-run | `api graphql` | 10 |  |  |  |
| 52933876849 | Atomaton Sub-Issue Closed / stop-run | `api repos/:repo/issues/:n/comments` | 4 |  |  |  |
| 52933876849 | Atomaton Sub-Issue Closed / stop-run | `api repos/:repo/issues/:n` | 3 |  |  |  |
| 52933876849 | Atomaton Sub-Issue Closed / stop-run | `pr list` | 2 |  |  |  |
| 52933876849 | Atomaton Sub-Issue Closed / stop-run | `api repos/:repo/issues/comments/:n` | 1 |  |  |  |
| 52933876849 | Atomaton Sub-Issue Closed / resume-waiting | `api repos/:repo/issues/:n` | 1 |  |  |  |
| 52933876849 | Atomaton Sub-Issue Closed / resume-waiting | `api repos/:repo/issues/:n/comments` | 1 |  |  |  |
| 52933876849 | Atomaton Sub-Issue Closed / strip-turn-labels | `api repos/:repo/issues/:n` | 2 |  |  |  |
| 52933876849 | Atomaton Sub-Issue Closed / strip-turn-labels | `api repos/:repo/issues/:n/labels/atomaton%2Fin-progress` | 1 |  |  |  |
| 52933876849 | Atomaton Sub-Issue Closed / aggregate | `api graphql` | 5 |  |  |  |
| 52933876849 | Atomaton Sub-Issue Closed / aggregate | `api repos/:repo/issues/:n/comments` | 5 |  |  |  |
| 52933876849 | Atomaton Sub-Issue Closed / aggregate | `api repos/:repo/issues/:n` | 2 |  |  |  |
| 52933876849 | Atomaton Sub-Issue Closed / aggregate | `api repos/:repo/collaborators/yuma-seno/permission` | 1 |  |  |  |
| 52933876849 | Atomaton Sub-Issue Closed / aggregate | `issue comment` | 1 |  |  |  |
| **52933872689#1** |  |  | 30 | 4 |  |  |
| 52933872689 | Atomaton Manual Comment / parse | `api graphql` | 9 |  |  |  |
| 52933872689 | Atomaton Manual Comment / parse | `run list` | 8 |  |  |  |
| 52933872689 | Atomaton Manual Comment / parse | `api repos/:repo/issues/:n/comments` | 5 |  |  |  |
| 52933872689 | Atomaton Manual Comment / parse | `api repos/:repo/issues/comments/:n` | 3 |  |  |  |
| 52933872689 | Atomaton Manual Comment / parse | `api repos/:repo/actions/runs/:n` | 2 |  |  |  |
| 52933872689 | Atomaton Manual Comment / parse | `api repos/:repo/collaborators/yuma-seno/permission` | 1 |  |  |  |
| 52933872689 | Atomaton Manual Comment / parse | `api repos/:repo/issues/:n` | 1 |  |  |  |
| 52933872689 | Atomaton Manual Comment / parse | `issue comment` | 1 |  |  |  |
| **52933880971#1** |  |  | 29 | 0 |  |  |
| 52933880971 | Atomaton Sub-Issue Closed / branch-guard | `api graphql` | 1 |  |  |  |
| 52933880971 | Atomaton Sub-Issue Closed / branch-guard | `api repos/:repo/collaborators/yuma-seno/permission` | 1 |  |  |  |
| 52933880971 | Atomaton Sub-Issue Closed / branch-guard | `api repos/:repo/git/matching-refs/heads/atomaton/issue-117` | 1 |  |  |  |
| 52933880971 | Atomaton Sub-Issue Closed / branch-guard | `api repos/:repo/issues/:n` | 1 |  |  |  |
| 52933880971 | Atomaton Sub-Issue Closed / branch-guard | `api repos/:repo/issues/:n/comments` | 1 |  |  |  |
| 52933880971 | Atomaton Sub-Issue Closed / stop-run | `api graphql` | 7 |  |  |  |
| 52933880971 | Atomaton Sub-Issue Closed / stop-run | `api repos/:repo/issues/:n/comments` | 2 |  |  |  |
| 52933880971 | Atomaton Sub-Issue Closed / stop-run | `pr list` | 2 |  |  |  |
| 52933880971 | Atomaton Sub-Issue Closed / stop-run | `api repos/:repo/collaborators/yuma-seno/permission` | 1 |  |  |  |
| 52933880971 | Atomaton Sub-Issue Closed / stop-run | `api repos/:repo/issues/:n` | 1 |  |  |  |
| 52933880971 | Atomaton Sub-Issue Closed / resume-waiting | `api repos/:repo/issues/:n` | 1 |  |  |  |
| 52933880971 | Atomaton Sub-Issue Closed / resume-waiting | `api repos/:repo/issues/:n/comments` | 1 |  |  |  |
| 52933880971 | Atomaton Sub-Issue Closed / dashboard | `api graphql` | 2 |  |  |  |
| 52933880971 | Atomaton Sub-Issue Closed / prune | `api graphql` | 1 |  |  |  |
| 52933880971 | Atomaton Sub-Issue Closed / prune | `api repos/:repo/collaborators/yuma-seno/permission` | 1 |  |  |  |
| 52933880971 | Atomaton Sub-Issue Closed / prune | `api repos/:repo/issues/:n/comments` | 1 |  |  |  |
| 52933880971 | Atomaton Sub-Issue Closed / strip-turn-labels | `api repos/:repo/issues/:n` | 2 |  |  |  |
| 52933880971 | Atomaton Sub-Issue Closed / strip-turn-labels | `api repos/:repo/issues/:n/labels/atomaton%2Fwaiting-for-person` | 1 |  |  |  |
| 52933880971 | Atomaton Sub-Issue Closed / check | `api graphql` | 1 |  |  |  |
| **52933880364#1** |  |  | 3 | 0 |  |  |
| 52933880364 | Atomaton Manual Comment / parse | `api repos/:repo/collaborators/yuma-seno/permission` | 1 |  |  |  |
| 52933880364 | Atomaton Manual Comment / parse | `api repos/:repo/issues/:n/comments` | 1 |  |  |  |
| 52933880364 | Atomaton Manual Comment / parse | `api repos/:repo/issues/comments/:n` | 1 |  |  |  |
| **52933885739#1** |  |  | 31 | 0 |  |  |
| 52933885739 | Atomaton Sub-Issue Closed / branch-guard | `api graphql` | 1 |  |  |  |
| 52933885739 | Atomaton Sub-Issue Closed / branch-guard | `api repos/:repo/collaborators/yuma-seno/permission` | 1 |  |  |  |
| 52933885739 | Atomaton Sub-Issue Closed / branch-guard | `api repos/:repo/git/matching-refs/heads/atomaton/issue-113` | 1 |  |  |  |
| 52933885739 | Atomaton Sub-Issue Closed / branch-guard | `api repos/:repo/issues/:n` | 1 |  |  |  |
| 52933885739 | Atomaton Sub-Issue Closed / branch-guard | `api repos/:repo/issues/:n/comments` | 1 |  |  |  |
| 52933885739 | Atomaton Sub-Issue Closed / strip-turn-labels | `api repos/:repo/issues/:n` | 2 |  |  |  |
| 52933885739 | Atomaton Sub-Issue Closed / strip-turn-labels | `api repos/:repo/issues/:n/labels/atomaton%2Fwaiting-for-person` | 1 |  |  |  |
| 52933885739 | Atomaton Sub-Issue Closed / prune | `api graphql` | 1 |  |  |  |
| 52933885739 | Atomaton Sub-Issue Closed / prune | `api repos/:repo/collaborators/yuma-seno/permission` | 1 |  |  |  |
| 52933885739 | Atomaton Sub-Issue Closed / prune | `api repos/:repo/issues/:n/comments` | 1 |  |  |  |
| 52933885739 | Atomaton Sub-Issue Closed / resume-waiting | `api repos/:repo/issues/:n` | 1 |  |  |  |
| 52933885739 | Atomaton Sub-Issue Closed / resume-waiting | `api repos/:repo/issues/:n/comments` | 1 |  |  |  |
| 52933885739 | Atomaton Sub-Issue Closed / stop-run | `api graphql` | 7 |  |  |  |
| 52933885739 | Atomaton Sub-Issue Closed / stop-run | `api repos/:repo/issues/:n/comments` | 4 |  |  |  |
| 52933885739 | Atomaton Sub-Issue Closed / stop-run | `pr list` | 2 |  |  |  |
| 52933885739 | Atomaton Sub-Issue Closed / stop-run | `api repos/:repo/collaborators/yuma-seno/permission` | 1 |  |  |  |
| 52933885739 | Atomaton Sub-Issue Closed / stop-run | `api repos/:repo/issues/:n` | 1 |  |  |  |
| 52933885739 | Atomaton Sub-Issue Closed / check | `api graphql` | 1 |  |  |  |
| 52933885739 | Atomaton Sub-Issue Closed / dashboard | `api graphql` | 2 |  |  |  |
| **52933884494#1** |  |  | 3 | 0 |  |  |
| 52933884494 | Atomaton Manual Comment / parse | `api repos/:repo/collaborators/yuma-seno/permission` | 1 |  |  |  |
| 52933884494 | Atomaton Manual Comment / parse | `api repos/:repo/issues/:n/comments` | 1 |  |  |  |
| 52933884494 | Atomaton Manual Comment / parse | `api repos/:repo/issues/comments/:n` | 1 |  |  |  |
| **52933875500#1** |  |  | 24 | 2 |  |  |
| 52933875500 | Atomaton Manual Comment / parse | `run list` | 8 |  |  |  |
| 52933875500 | Atomaton Manual Comment / parse | `api repos/:repo/issues/:n/comments` | 4 |  |  |  |
| 52933875500 | Atomaton Manual Comment / parse | `api graphql` | 3 |  |  |  |
| 52933875500 | Atomaton Manual Comment / parse | `api repos/:repo/issues/comments/:n` | 3 |  |  |  |
| 52933875500 | Atomaton Manual Comment / parse | `api repos/:repo/actions/runs/:n` | 2 |  |  |  |
| 52933875500 | Atomaton Manual Comment / parse | `api repos/:repo/issues/:n` | 2 |  |  |  |
| 52933875500 | Atomaton Manual Comment / parse | `api repos/:repo/collaborators/yuma-seno/permission` | 1 |  |  |  |
| 52933875500 | Atomaton Manual Comment / parse | `issue comment` | 1 |  |  |  |
| **52933626911#1** |  |  | 139 | 44 | 39 | 48 |
| 52933626911 | Atomaton Runner / run | `api graphql` | 52 |  |  |  |
| 52933626911 | Atomaton Runner / run | `api repos/:repo/issues/:n/comments` | 33 |  |  |  |
| 52933626911 | Atomaton Runner / run | `api repos/:repo/issues/:n` | 26 |  |  |  |
| 52933626911 | Atomaton Runner / run | `run list` | 12 |  |  |  |
| 52933626911 | Atomaton Runner / run | `api repos/:repo/collaborators/yuma-seno/permission` | 6 |  |  |  |
| 52933626911 | Atomaton Runner / run | `api rate_limit` | 2 |  |  |  |
| 52933626911 | Atomaton Runner / run | `api repos/:repo/issues/comments/:n` | 2 |  |  |  |
| 52933626911 | Atomaton Runner / run | `api repos/:repo/actions/runs/:n` | 1 |  |  |  |
| 52933626911 | Atomaton Runner / run | `api repos/:repo/collaborators` | 1 |  |  |  |
| 52933626911 | Atomaton Runner / run | `api repos/:repo/git/matching-refs/heads/atomaton/issue-119` | 1 |  |  |  |
| 52933626911 | Atomaton Runner / run | `api repos/:repo/git/matching-refs/heads/atomaton/issue-120` | 1 |  |  |  |
| 52933626911 | Atomaton Runner / run | `api repos/:repo/pulls` | 1 |  |  |  |
| 52933626911 | Atomaton Runner / run | `pr list` | 1 |  |  |  |
| **52934774128#1** |  |  | 1 | 0 |  |  |
| 52934774128 | Atomaton Entry / route | `api repos/:repo/issues/:n` | 1 |  |  |  |
| **52934783165#1** |  |  | 138 | 28 | 19 | 25 |
| 52934783165 | Atomaton Manual Comment / parse | `run list` | 4 |  |  |  |
| 52934783165 | Atomaton Manual Comment / parse | `api repos/:repo/collaborators/yuma-seno/permission` | 3 |  |  |  |
| 52934783165 | Atomaton Manual Comment / parse | `api repos/:repo/issues/:n/comments` | 3 |  |  |  |
| 52934783165 | Atomaton Manual Comment / parse | `api repos/:repo/issues/:n` | 2 |  |  |  |
| 52934783165 | Atomaton Manual Comment / parse | `api graphql` | 1 |  |  |  |
| 52934783165 | Atomaton Manual Comment / parse | `api repos/:repo/issues/comments/:n` | 1 |  |  |  |
| 52934783165 | Atomaton Manual Comment / run | `api graphql` | 38 |  |  |  |
| 52934783165 | Atomaton Manual Comment / run | `api repos/:repo/issues/:n/comments` | 27 |  |  |  |
| 52934783165 | Atomaton Manual Comment / run | `api repos/:repo/issues/:n` | 20 |  |  |  |
| 52934783165 | Atomaton Manual Comment / run | `run list` | 9 |  |  |  |
| 52934783165 | Atomaton Manual Comment / run | `api repos/:repo/collaborators/yuma-seno/permission` | 8 |  |  |  |
| 52934783165 | Atomaton Manual Comment / run | `label create` | 3 |  |  |  |
| 52934783165 | Atomaton Manual Comment / run | `api rate_limit` | 2 |  |  |  |
| 52934783165 | Atomaton Manual Comment / run | `api repos/:repo/actions/runs/:n` | 2 |  |  |  |
| 52934783165 | Atomaton Manual Comment / run | `api repos/:repo/collaborators` | 2 |  |  |  |
| 52934783165 | Atomaton Manual Comment / run | `api repos/:repo/issues/comments/:n` | 2 |  |  |  |
| 52934783165 | Atomaton Manual Comment / run | `issue view` | 2 |  |  |  |
| 52934783165 | Atomaton Manual Comment / run | `api repos/:repo/git/matching-refs/heads/atomaton/issue-121` | 1 |  |  |  |
| 52934783165 | Atomaton Manual Comment / run | `api repos/:repo/git/ref/heads/atomaton/issue-121` | 1 |  |  |  |
| 52934783165 | Atomaton Manual Comment / run | `api repos/:repo/issues/:n/labels` | 1 |  |  |  |
| 52934783165 | Atomaton Manual Comment / run | `issue comment` | 1 |  |  |  |
| 52934783165 | Atomaton Manual Comment / run | `issue create` | 1 |  |  |  |
| 52934783165 | Atomaton Manual Comment / run | `issue edit` | 1 |  |  |  |
| 52934783165 | Atomaton Manual Comment / run | `issue list` | 1 |  |  |  |
| 52934783165 | Atomaton Manual Comment / run | `pr list` | 1 |  |  |  |
| 52934783165 | Atomaton Manual Comment / run | `workflow run` | 1 |  |  |  |
| **52935099628#1** |  |  | 170 | 19 | 26 | 36 |
| 52935099628 | Atomaton Runner / run | `api graphql` | 78 |  |  |  |
| 52935099628 | Atomaton Runner / run | `api repos/:repo/issues/:n/comments` | 33 |  |  |  |
| 52935099628 | Atomaton Runner / run | `api repos/:repo/issues/:n` | 24 |  |  |  |
| 52935099628 | Atomaton Runner / run | `run list` | 8 |  |  |  |
| 52935099628 | Atomaton Runner / run | `api repos/:repo/issues/comments/:n` | 3 |  |  |  |
| 52935099628 | Atomaton Runner / run | `issue view` | 3 |  |  |  |
| 52935099628 | Atomaton Runner / run | `api rate_limit` | 2 |  |  |  |
| 52935099628 | Atomaton Runner / run | `api repos/:repo/collaborators/yuma-seno/permission` | 2 |  |  |  |
| 52935099628 | Atomaton Runner / run | `api repos/:repo/git/matching-refs/heads/atomaton/issue-121` | 2 |  |  |  |
| 52935099628 | Atomaton Runner / run | `api repos/:repo/git/matching-refs/heads/atomaton/issue-122` | 2 |  |  |  |
| 52935099628 | Atomaton Runner / run | `api repos/:repo/pulls` | 2 |  |  |  |
| 52935099628 | Atomaton Runner / run | `issue comment` | 2 |  |  |  |
| 52935099628 | Atomaton Runner / run | `pr list` | 2 |  |  |  |
| 52935099628 | Atomaton Runner / run | `api repos/:repo/collaborators` | 1 |  |  |  |
| 52935099628 | Atomaton Runner / run | `api repos/:repo/git/refs` | 1 |  |  |  |
| 52935099628 | Atomaton Runner / run | `api repos/:repo/issues/:n/labels` | 1 |  |  |  |
| 52935099628 | Atomaton Runner / run | `api repos/:repo/issues/:n/labels/atomaton%2Fin-progress` | 1 |  |  |  |
| 52935099628 | Atomaton Runner / run | `issue close` | 1 |  |  |  |
| 52935099628 | Atomaton Runner / run | `label create` | 1 |  |  |  |
| 52935099628 | Atomaton Runner / run | `workflow run` | 1 |  |  |  |
| **52935568739#1** |  |  | 55 | 13 |  |  |
| 52935568739 | Atomaton Check / atomaton-check | `api repos/:repo/commits/:sha/branches-where-head` | 1 |  |  |  |
| 52935568739 | Atomaton Check / atomaton-check | `api repos/:repo/issues/:n/comments` | 1 |  |  |  |
| 52935568739 | Atomaton Check / signal-validation | `api repos/:repo/commits/c424f99c4546765a90b1169cc8f48f2130863a74/check-runs` | 1 |  |  |  |
| 52935568739 | Atomaton Check / launch-gate | `api graphql` | 19 |  |  |  |
| 52935568739 | Atomaton Check / launch-gate | `api repos/:repo/issues/:n/comments` | 13 |  |  |  |
| 52935568739 | Atomaton Check / launch-gate | `api repos/:repo/issues/:n` | 12 |  |  |  |
| 52935568739 | Atomaton Check / launch-gate | `issue comment` | 2 |  |  |  |
| 52935568739 | Atomaton Check / launch-gate | `api repos/:repo/collaborators/yuma-seno/permission` | 1 |  |  |  |
| 52935568739 | Atomaton Check / launch-gate | `api repos/:repo/git/ref/heads/atomaton/issue-121` | 1 |  |  |  |
| 52935568739 | Atomaton Check / launch-gate | `issue edit` | 1 |  |  |  |
| 52935568739 | Atomaton Check / launch-gate | `issue reopen` | 1 |  |  |  |
| 52935568739 | Atomaton Check / launch-gate | `label create` | 1 |  |  |  |
| 52935568739 | Atomaton Check / launch-gate | `workflow run` | 1 |  |  |  |
| **52935370811#1** |  |  | 99 | 23 | 13 | 16 |
| 52935370811 | Atomaton Runner / run | `api graphql` | 28 |  |  |  |
| 52935370811 | Atomaton Runner / run | `api repos/:repo/issues/:n/comments` | 20 |  |  |  |
| 52935370811 | Atomaton Runner / run | `api repos/:repo/issues/:n` | 17 |  |  |  |
| 52935370811 | Atomaton Runner / run | `run list` | 8 |  |  |  |
| 52935370811 | Atomaton Runner / run | `api repos/:repo/collaborators/yuma-seno/permission` | 7 |  |  |  |
| 52935370811 | Atomaton Runner / run | `api repos/:repo/issues/comments/:n` | 3 |  |  |  |
| 52935370811 | Atomaton Runner / run | `api rate_limit` | 2 |  |  |  |
| 52935370811 | Atomaton Runner / run | `api repos/:repo/actions/runs/:n` | 2 |  |  |  |
| 52935370811 | Atomaton Runner / run | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 2 |  |  |  |
| 52935370811 | Atomaton Runner / run | `api repos/:repo/collaborators` | 2 |  |  |  |
| 52935370811 | Atomaton Runner / run | `issue comment` | 2 |  |  |  |
| 52935370811 | Atomaton Runner / run | `api repos/:repo/git/matching-refs/heads/atomaton/issue-121` | 1 |  |  |  |
| 52935370811 | Atomaton Runner / run | `api repos/:repo/git/ref/heads/atomaton/issue-121` | 1 |  |  |  |
| 52935370811 | Atomaton Runner / run | `api repos/:repo/pulls` | 1 |  |  |  |
| 52935370811 | Atomaton Runner / run | `pr list` | 1 |  |  |  |
| 52935370811 | Atomaton Runner / run | `workflow run` | 1 |  |  |  |
| 52935370811 | Atomaton Runner / run | `workflow view` | 1 |  |  |  |
| **52935883276#1** |  |  | 23 | 0 | 18 | 1 |
| 52935883276 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 52935883276 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 15 |  |  |  |
| 52935883276 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 52935883276 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 52935883276 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 52935883276 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **52936038443#1** |  |  | 8 | 1 |  |  |
| 52936038443 | Atomaton Validate PR / validate | `api repos/:repo/commits/f76ae53a60cb2030587b26e9162907aa2f8e0473/check-runs` | 2 |  |  |  |
| 52936038443 | Atomaton Validate PR / validate | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 1 |  |  |  |
| 52936038443 | Atomaton Validate PR / validate | `api repos/:repo/check-runs` | 1 |  |  |  |
| 52936038443 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/atomaton/issue-121` | 1 |  |  |  |
| 52936038443 | Atomaton Validate PR / validate | `pr view` | 1 |  |  |  |
| 52936038443 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
| 52936038443 | Atomaton Validate PR / validate | `workflow view` | 1 |  |  |  |
| **52936295351#1** |  |  | 43 | 9 |  |  |
| 52936295351 | Atomaton Validate PR / validate | `api graphql` | 10 |  |  |  |
| 52936295351 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n/comments` | 10 |  |  |  |
| 52936295351 | Atomaton Validate PR / validate | `run list` | 8 |  |  |  |
| 52936295351 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n` | 5 |  |  |  |
| 52936295351 | Atomaton Validate PR / validate | `api repos/:repo/commits/f76ae53a60cb2030587b26e9162907aa2f8e0473/check-runs` | 2 |  |  |  |
| 52936295351 | Atomaton Validate PR / validate | `pr view` | 2 |  |  |  |
| 52936295351 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n` | 1 |  |  |  |
| 52936295351 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n/jobs` | 1 |  |  |  |
| 52936295351 | Atomaton Validate PR / validate | `api repos/:repo/check-runs/:n` | 1 |  |  |  |
| 52936295351 | Atomaton Validate PR / validate | `api repos/:repo/collaborators/yuma-seno/permission` | 1 |  |  |  |
| 52936295351 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/atomaton/issue-121` | 1 |  |  |  |
| 52936295351 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
| **52937541643#1** |  |  | 8 | 1 |  |  |
| 52937541643 | Atomaton Validate PR / validate | `api repos/:repo/commits/0a4ff17a1a313cec81656042dfa0b88ed790c061/check-runs` | 2 |  |  |  |
| 52937541643 | Atomaton Validate PR / validate | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 1 |  |  |  |
| 52937541643 | Atomaton Validate PR / validate | `api repos/:repo/check-runs` | 1 |  |  |  |
| 52937541643 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 52937541643 | Atomaton Validate PR / validate | `pr view` | 1 |  |  |  |
| 52937541643 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
| 52937541643 | Atomaton Validate PR / validate | `workflow view` | 1 |  |  |  |
| **52937905869#1** |  |  | 39 | 9 |  |  |
| 52937905869 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n/comments` | 9 |  |  |  |
| 52937905869 | Atomaton Validate PR / validate | `api graphql` | 8 |  |  |  |
| 52937905869 | Atomaton Validate PR / validate | `run list` | 8 |  |  |  |
| 52937905869 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n` | 4 |  |  |  |
| 52937905869 | Atomaton Validate PR / validate | `api repos/:repo/commits/0a4ff17a1a313cec81656042dfa0b88ed790c061/check-runs` | 2 |  |  |  |
| 52937905869 | Atomaton Validate PR / validate | `pr view` | 2 |  |  |  |
| 52937905869 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n` | 1 |  |  |  |
| 52937905869 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n/jobs` | 1 |  |  |  |
| 52937905869 | Atomaton Validate PR / validate | `api repos/:repo/check-runs/:n` | 1 |  |  |  |
| 52937905869 | Atomaton Validate PR / validate | `api repos/:repo/collaborators/yuma-seno/permission` | 1 |  |  |  |
| 52937905869 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 52937905869 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
