# Agent metrics

Read from the sessions stored on this branch. Nothing here is recorded specially: every number is something the agents already wrote down while working.

Generated 2026-12-31.

A session appears in a dated window only if it recorded when its runs ended. Sessions from before run recording existed are counted under All time alone, so the dated windows are thinner than the project was — that gap closes as new sessions arrive, not by anything changing here.

## Runs

| window | runs | gave up | median seconds | longest | median round trips | median seconds each |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Last 7 days | 13 | 0% | 37 | 194 | 3 | 9.3 |
| Last 30 days | 37 | 0% | 28 | 391 | 4 | 7.3 |
| Last year | 47 | 2.1% | 34 | 3,201 | 5 | 7.5 |
| All time | 47 | 2.1% | 34 | 3,201 | 5 | 7.5 |

**Gave up** is every ending that is not `completed` — a ceiling reached, a person asking, a provider hanging up, a loop cut short. Each one is a mechanism deciding the run should not continue, which is worth watching whether or not it was right.

What is left over is not the same as work delivered. `completed` is the core saying its own loop ended rather than being stopped — it says nothing about whether the run produced a report. **Ran to an end without a report**, in each window below, is that question asked separately.

| ended because | runs |
| --- | ---: |
| `completed` | 46 |
| `stopped` | 1 |

## Last 7 days

8 sessions.

**Ran to an end without a report:** 3 of 8 sessions whose last run the core recorded as `completed` — 37.5%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**3,006,752 tokens** over 5 runs that reported them, **98.8% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**72.4% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 375,111 | 1,383,298 | 1,383,298 | 1,383,298 | 3,006,752 |
| messages per session | 32 | 77 | 77 | 77 | 269 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 4 | 50% |
| `atomaton` | 2 | 25% |
| `engineer` | 2 | 25% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 31 | 0 | 0 | 0% |
| `bash` | 13 | 0 | 0 | 0% |
| `fetch` | 6 | 0 | 0 | 0% |
| `grep` | 6 | 0 | 0 | 0% |
| `check_merge_readiness` | 4 | 0 | 0 | 0% |
| `get_pr` | 4 | 0 | 0 | 0% |
| `search_issues` | 4 | 0 | 0 | 0% |
| `get_issue_comments` | 3 | 0 | 0 | 0% |
| `launch_sub_agent` | 3 | 0 | 0 | 0% |
| `load_skill` | 3 | 0 | 0 | 0% |
| `commit_and_push` | 2 | 0 | 0 | 0% |
| `create_pr` | 2 | 0 | 0 | 0% |
| `create_sub_issue` | 2 | 0 | 0 | 0% |
| `delegate` | 2 | 0 | 0 | 0% |
| `get_check_runs` | 2 | 0 | 0 | 0% |
| `get_issue` | 2 | 0 | 0 | 0% |
| `get_pr_reviews` | 2 | 0 | 0 | 0% |
| `merge_pr` | 2 | 0 | 0 | 0% |
| `request_close_issue` | 2 | 0 | 0 | 0% |
| `get_issue_family` | 1 | 0 | 0 | 0% |
| `get_pr_diff` | 1 | 0 | 0 | 0% |
| `glob` | 1 | 0 | 0 | 0% |
| `list_issues` | 1 | 0 | 0 | 0% |
| `list_prs` | 1 | 0 | 0 | 0% |
| `merge_base_into_branch` | 1 | 0 | 0 | 0% |
| `return_to_parent` | 1 | 0 | 0 | 0% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 10 | 76.9% |
| `edit` | 3 | 23.1% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 3 | 100% |

## Last 30 days

28 sessions.

**Ran to an end without a report:** 6 of 28 sessions whose last run the core recorded as `completed` — 21.4%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**9,724,128 tokens** over 21 runs that reported them, **98.3% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**84.2% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 218,757 | 1,297,961 | 1,490,172 | 1,490,172 | 9,724,128 |
| messages per session | 21 | 61 | 84 | 84 | 800 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 13 | 46.4% |
| `atomaton` | 8 | 28.6% |
| `engineer` | 6 | 21.4% |
| `architect` | 1 | 3.6% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 90 | 0 | 0 | 0% |
| `grep` | 50 | 0 | 0 | 0% |
| `bash` | 47 | 1 | 2 | 2.1% |
| `list` | 19 | 0 | 0 | 0% |
| `fetch` | 17 | 1 | 0 | 5.9% |
| `check_merge_readiness` | 13 | 0 | 0 | 0% |
| `get_pr` | 13 | 0 | 0 | 0% |
| `commit_and_push` | 9 | 0 | 0 | 0% |
| `get_issue_comments` | 9 | 0 | 0 | 0% |
| `get_check_runs` | 7 | 0 | 0 | 0% |
| `get_issue` | 7 | 0 | 0 | 0% |
| `load_skill` | 7 | 0 | 0 | 0% |
| `create_pr` | 6 | 1 | 0 | 16.7% |
| `get_pr_diff` | 6 | 0 | 0 | 0% |
| `get_pr_reviews` | 6 | 0 | 0 | 0% |
| `request_close_issue` | 6 | 0 | 0 | 0% |
| `merge_pr` | 5 | 0 | 0 | 0% |
| `glob` | 4 | 0 | 0 | 0% |
| `list_pr_review_comments` | 4 | 0 | 0 | 0% |
| `search_issues` | 4 | 0 | 0 | 0% |
| `edit` | 3 | 0 | 0 | 0% |
| `get_branch` | 3 | 0 | 0 | 0% |
| `launch_sub_agent` | 3 | 0 | 0 | 0% |
| `list_prs` | 3 | 0 | 0 | 0% |
| `create_sub_issue` | 2 | 0 | 0 | 0% |
| `delegate` | 2 | 0 | 0 | 0% |
| `delegate_readonly` | 2 | 0 | 0 | 0% |
| `get_issue_family` | 1 | 0 | 0 | 0% |
| `list_issues` | 1 | 0 | 0 | 0% |
| `merge_base_into_branch` | 1 | 0 | 0 | 0% |
| `return_to_parent` | 1 | 0 | 0 | 0% |
| `sync_branch` | 1 | 1 | 0 | 100% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 40 | 85.1% |
| `edit` | 6 | 12.8% |
| `search` | 1 | 2.1% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 6 | 85.7% |
| `web-search` | 1 | 14.3% |

## Last year

34 sessions.

**Ran to an end without a report:** 6 of 33 sessions whose last run the core recorded as `completed` — 18.2%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**14,396,351 tokens** over 27 runs that reported them, **98.2% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**84.6% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 353,028 | 1,297,961 | 1,490,172 | 1,490,172 | 14,396,351 |
| messages per session | 28 | 67 | 99 | 99 | 1,192 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 16 | 47.1% |
| `atomaton` | 11 | 32.4% |
| `engineer` | 6 | 17.6% |
| `architect` | 1 | 2.9% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 145 | 0 | 0 | 0% |
| `bash` | 97 | 5 | 8 | 5.2% |
| `grep` | 79 | 0 | 0 | 0% |
| `fetch` | 34 | 2 | 0 | 5.9% |
| `list` | 31 | 0 | 0 | 0% |
| `get_pr` | 18 | 0 | 0 | 0% |
| `check_merge_readiness` | 17 | 0 | 0 | 0% |
| `commit_and_push` | 15 | 1 | 0 | 6.7% |
| `get_issue_comments` | 14 | 0 | 0 | 0% |
| `load_skill` | 11 | 0 | 0 | 0% |
| `get_check_runs` | 10 | 0 | 0 | 0% |
| `get_pr_reviews` | 9 | 0 | 0 | 0% |
| `create_pr` | 8 | 1 | 0 | 12.5% |
| `edit` | 8 | 0 | 0 | 0% |
| `get_issue` | 7 | 0 | 0 | 0% |
| `get_pr_diff` | 7 | 0 | 0 | 0% |
| `request_close_issue` | 7 | 0 | 0 | 0% |
| `glob` | 6 | 0 | 0 | 0% |
| `get_branch` | 5 | 0 | 0 | 0% |
| `list_pr_review_comments` | 5 | 0 | 0 | 0% |
| `merge_pr` | 5 | 0 | 0 | 0% |
| `list_prs` | 4 | 0 | 0 | 0% |
| `search_issues` | 4 | 0 | 0 | 0% |
| `delegate_readonly` | 3 | 0 | 0 | 0% |
| `launch_sub_agent` | 3 | 0 | 0 | 0% |
| `create_sub_issue` | 2 | 0 | 0 | 0% |
| `delegate` | 2 | 0 | 0 | 0% |
| `list_issues` | 2 | 0 | 0 | 0% |
| `write` | 2 | 0 | 0 | 0% |
| `attach_file` | 1 | 1 | 0 | 100% |
| `create_root_issue` | 1 | 0 | 0 | 0% |
| `get_issue_family` | 1 | 0 | 0 | 0% |
| `merge_base_into_branch` | 1 | 0 | 0 | 0% |
| `return_to_parent` | 1 | 0 | 0 | 0% |
| `search_code` | 1 | 0 | 0 | 0% |
| `search_remote_code` | 1 | 1 | 0 | 100% |
| `sync_branch` | 1 | 1 | 0 | 100% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 73 | 75.3% |
| `edit` | 8 | 8.2% |
| `search` | 8 | 8.2% |
| `open` | 4 | 4.1% |
| `verify` | 4 | 4.1% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 10 | 90.9% |
| `web-search` | 1 | 9.1% |

## All time

37 sessions.

**Ran to an end without a report:** 6 of 33 sessions whose last run the core recorded as `completed` — 18.2%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

Neither figure covers 3 sessions with no run record at all — without one, neither question can be asked. Everything from before atoma recorded its runs is in there.

**14,396,351 tokens** over 27 runs that reported them, **98.2% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**84.6% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 353,028 | 1,297,961 | 1,490,172 | 1,490,172 | 14,396,351 |
| messages per session | 21 | 67 | 99 | 99 | 1,207 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 19 | 51.4% |
| `atomaton` | 11 | 29.7% |
| `engineer` | 6 | 16.2% |
| `architect` | 1 | 2.7% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 145 | 0 | 0 | 0% |
| `bash` | 97 | 5 | 8 | 5.2% |
| `grep` | 79 | 0 | 0 | 0% |
| `fetch` | 34 | 2 | 0 | 5.9% |
| `list` | 31 | 0 | 0 | 0% |
| `get_pr` | 18 | 0 | 0 | 0% |
| `check_merge_readiness` | 17 | 0 | 0 | 0% |
| `commit_and_push` | 15 | 1 | 0 | 6.7% |
| `get_issue_comments` | 14 | 0 | 0 | 0% |
| `load_skill` | 11 | 0 | 0 | 0% |
| `get_check_runs` | 10 | 0 | 0 | 0% |
| `get_pr_reviews` | 9 | 0 | 0 | 0% |
| `create_pr` | 8 | 1 | 0 | 12.5% |
| `edit` | 8 | 0 | 0 | 0% |
| `get_issue` | 7 | 0 | 0 | 0% |
| `get_pr_diff` | 7 | 0 | 0 | 0% |
| `request_close_issue` | 7 | 0 | 0 | 0% |
| `glob` | 6 | 0 | 0 | 0% |
| `get_branch` | 5 | 0 | 0 | 0% |
| `list_pr_review_comments` | 5 | 0 | 0 | 0% |
| `merge_pr` | 5 | 0 | 0 | 0% |
| `list_prs` | 4 | 0 | 0 | 0% |
| `search_issues` | 4 | 0 | 0 | 0% |
| `delegate_readonly` | 3 | 0 | 0 | 0% |
| `launch_sub_agent` | 3 | 0 | 0 | 0% |
| `create_sub_issue` | 2 | 0 | 0 | 0% |
| `delegate` | 2 | 0 | 0 | 0% |
| `list_issues` | 2 | 0 | 0 | 0% |
| `write` | 2 | 0 | 0 | 0% |
| `attach_file` | 1 | 1 | 0 | 100% |
| `create_root_issue` | 1 | 0 | 0 | 0% |
| `get_issue_family` | 1 | 0 | 0 | 0% |
| `merge_base_into_branch` | 1 | 0 | 0 | 0% |
| `return_to_parent` | 1 | 0 | 0 | 0% |
| `search_code` | 1 | 0 | 0 | 0% |
| `search_remote_code` | 1 | 1 | 0 | 100% |
| `sync_branch` | 1 | 1 | 0 | 100% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 73 | 75.3% |
| `edit` | 8 | 8.2% |
| `search` | 8 | 8.2% |
| `open` | 4 | 4.1% |
| `verify` | 4 | 4.1% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 10 | 90.9% |
| `web-search` | 1 | 9.1% |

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
| `atomaton-github-mcp/merge_pr` | 2 | 90 | 45.0 | `api graphql` 24, `api repos/:repo/issues/:n/comments` 23, `api repos/:repo/issues/:n` 19, `api repos/:repo/actions/runs` 2, `api repos/:repo/actions/workflows/atomaton-check.yml/runs` 2, `api repos/:repo/collaborators/yuma-seno/permission` 2, `api repos/:repo/pulls` 2, `api repos/:repo/pulls/:n/files` 2, `pr merge` 2, `pr view` 2, `workflow run` 2, `api repos/:repo/commits/8b2194c9711e3f7e0d926473d96e64de3e08878c/check-runs` 1, `api repos/:repo/commits/917ed6e07fd13c5abdccd93eaec7a1b3463b205e/check-runs` 1, `api repos/:repo/compare/atomaton/issue-113...917ed6e07fd13c5abdccd93eaec7a1b3463b205e` 1, `api repos/:repo/compare/main...8b2194c9711e3f7e0d926473d96e64de3e08878c` 1, `api repos/:repo/git/refs/heads/atomaton/issue-113` 1, `api repos/:repo/git/refs/heads/atomaton/issue-114` 1, `api repos/:repo/rules/branches/atomaton/issue-113` 1, `api repos/:repo/rules/branches/main` 1 |
| `atomaton-mcp-server/launch_sub_agent` | 2 | 81 | 40.5 | `api graphql` 27, `api repos/:repo/issues/:n/comments` 20, `api repos/:repo/issues/:n` 17, `issue comment` 3, `workflow run` 3, `api repos/:repo/collaborators/yuma-seno/permission` 2, `api repos/:repo/git/ref/heads/atomaton/issue-113` 2, `issue edit` 2, `label create` 2, `api repos/:repo/collaborators` 1, `issue reopen` 1, `run list` 1 |
| `atomaton-github-mcp/create_pr` | 2 | 60 | 30.0 | `api graphql` 17, `api repos/:repo/issues/:n/comments` 14, `api repos/:repo/issues/:n` 12, `api repos/:repo/collaborators` 2, `api repos/:repo/issues/comments/:n` 2, `api repos/:repo/pulls/:n/files` 2, `issue comment` 2, `pr create` 2, `run list` 2, `workflow run` 2, `api repos/:repo/collaborators/yuma-seno/permission` 1, `api repos/:repo/git/matching-refs/heads/atomaton/issue-113` 1, `api repos/:repo/pulls` 1 |
| `atomaton-github-mcp/request_close_issue` | 2 | 55 | 27.5 | `api graphql` 23, `api repos/:repo/issues/:n/comments` 12, `api repos/:repo/issues/:n` 9, `issue comment` 3, `api repos/:repo/collaborators/yuma-seno/permission` 2, `issue view` 2, `api repos/:repo/git/matching-refs/heads/atomaton/issue-113` 1, `api repos/:repo/git/matching-refs/heads/atomaton/issue-114` 1, `issue close` 1, `workflow run` 1 |
| `atomaton-github-mcp/return_to_parent` | 1 | 52 | 52.0 | `api graphql` 28, `api repos/:repo/issues/:n/comments` 13, `api repos/:repo/issues/:n` 6, `issue comment` 2, `api repos/:repo/collaborators/yuma-seno/permission` 1, `issue close` 1, `workflow run` 1 |
| `atomaton-github-mcp/check_merge_readiness` | 3 | 27 | 9.0 | `api graphql` 3, `api repos/:repo/actions/runs` 3, `api repos/:repo/actions/workflows/atomaton-check.yml/runs` 3, `api repos/:repo/issues/:n/comments` 3, `api repos/:repo/pulls/:n/files` 3, `pr view` 3, `api repos/:repo/rules/branches/main` 2, `api repos/:repo/commits/8b2194c9711e3f7e0d926473d96e64de3e08878c/check-runs` 1, `api repos/:repo/commits/917ed6e07fd13c5abdccd93eaec7a1b3463b205e/check-runs` 1, `api repos/:repo/commits/9a4866d24357e29f9d27dac750efb9f32bdb577b/check-runs` 1, `api repos/:repo/compare/atomaton/issue-113...917ed6e07fd13c5abdccd93eaec7a1b3463b205e` 1, `api repos/:repo/compare/main...8b2194c9711e3f7e0d926473d96e64de3e08878c` 1, `api repos/:repo/compare/main...9a4866d24357e29f9d27dac750efb9f32bdb577b` 1, `api repos/:repo/rules/branches/atomaton/issue-113` 1 |
| `atomaton-github-mcp/commit_and_push` | 2 | 21 | 10.5 | `api graphql` 6, `api repos/:repo/issues/:n/comments` 3, `api repos/:repo/issues/:n` 2, `pr list` 2, `api repos/:repo/collaborators/yuma-seno/permission` 1, `api repos/:repo/git/matching-refs/heads/atomaton/issue-113` 1, `api repos/:repo/git/matching-refs/heads/atomaton/issue-114` 1, `api repos/:repo/git/refs` 1, `api repos/:repo/pulls` 1, `api repos/:repo/pulls/:n/files` 1, `run list` 1, `workflow run` 1 |
| `atomaton-search-mcp/search_issues` | 4 | 15 | 3.8 | `api repos/:repo/issues` 7, `api repos/:repo/issues/:n/comments` 3, `api repos/:repo/issues/comments` 3, `api rate_limit` 2 |
| `atomaton-github-mcp/create_sub_issue` | 1 | 13 | 13.0 | `api graphql` 4, `api repos/:repo/issues/:n` 2, `api repos/:repo/issues/:n/comments` 2, `api repos/:repo/collaborators` 1, `api repos/:repo/collaborators/yuma-seno/permission` 1, `issue create` 1, `issue list` 1, `label create` 1 |
| `atomaton-github-mcp/get_issue_comments` | 3 | 9 | 3.0 | `api graphql` 6, `issue view` 3 |
| `atomaton-github-mcp/get_issue` | 2 | 8 | 4.0 | `api graphql` 6, `issue view` 2 |
| `atomaton-github-mcp/merge_base_into_branch` | 1 | 6 | 6.0 | `api graphql` 3, `api repos/:repo/collaborators/yuma-seno/permission` 1, `api repos/:repo/issues/:n` 1, `api repos/:repo/issues/:n/comments` 1 |
| `atomaton-github-mcp/get_pr` | 5 | 5 | 1.0 | `pr view` 5 |
| `atomaton-github-mcp/get_pr_reviews` | 3 | 3 | 1.0 | `pr view` 3 |
| `atomaton-github-mcp/list_prs` | 1 | 2 | 2.0 | `api graphql` 1, `pr list` 1 |
| `atomaton-github-mcp/get_check_runs` | 1 | 1 | 1.0 | `api repos/:repo/commits/9a4866d24357e29f9d27dac750efb9f32bdb577b/check-runs` 1 |
| `atomaton-github-mcp/get_pr_diff` | 1 | 1 | 1.0 | `api repos/:repo/pulls/:n` 1 |
| `atomaton-github-mcp/list_issues` | 1 | 1 | 1.0 | `issue list` 1 |
| `atomaton-files-mcp/read` | 92 | 0 | 0.0 |  |
| `atomaton-files-mcp/read@untrusted` | 13 | 0 | 0.0 |  |
| `atomaton-shell-mcp/bash@untrusted` | 13 | 0 | 0.0 |  |
| `atomaton-files-mcp/grep@untrusted` | 9 | 0 | 0.0 |  |
| `atomaton-files-mcp/grep` | 4 | 0 | 0.0 |  |
| `atomaton-web-mcp/fetch` | 3 | 0 | 0.0 |  |
| `atomaton-delegate-mcp/delegate` | 2 | 0 | 0.0 |  |
| `atomaton-files-mcp/glob` | 1 | 0 | 0.0 |  |
| `atomaton-files-mcp/glob@untrusted` | 1 | 0 | 0.0 |  |
| `atomaton-github-mcp/get_issue_family` | 1 | 0 | 0.0 |  |

### Last hour, all runs

| workflow | endpoint | calls |
| --- | --- | --- |
| **Atomaton Runner** | (all) | 1068 |
| Atomaton Runner | `api graphql` | 317 |
| Atomaton Runner | `api repos/:repo/issues/:n/comments` | 222 |
| Atomaton Runner | `api repos/:repo/issues/:n` | 184 |
| Atomaton Runner | `run list` | 74 |
| Atomaton Runner | `api repos/:repo/collaborators/yuma-seno/permission` | 33 |
| Atomaton Runner | `pr view` | 24 |
| Atomaton Runner | `api repos/:repo/issues/comments/:n` | 22 |
| Atomaton Runner | `api rate_limit` | 16 |
| Atomaton Runner | `api repos/:repo/collaborators` | 11 |
| Atomaton Runner | `api repos/:repo/pulls/:n/files` | 10 |
| Atomaton Runner | `api repos/:repo/git/matching-refs/heads/atomaton/issue-113` | 9 |
| Atomaton Runner | `issue comment` | 9 |
| Atomaton Runner | `pr list` | 9 |
| Atomaton Runner | `api repos/:repo/actions/runs` | 8 |
| Atomaton Runner | `api repos/:repo/actions/runs/:n` | 8 |
| Atomaton Runner | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 8 |
| Atomaton Runner | `api repos/:repo/pulls` | 8 |
| Atomaton Runner | `api repos/:repo/pulls/:n` | 8 |
| Atomaton Runner | `api repos/:repo/commits/8b2194c9711e3f7e0d926473d96e64de3e08878c/check-runs` | 7 |
| Atomaton Runner | `api repos/:repo/commits/917ed6e07fd13c5abdccd93eaec7a1b3463b205e/check-runs` | 7 |
| Atomaton Runner | `api repos/:repo/rules/branches/atomaton/issue-113` | 7 |
| Atomaton Runner | `api repos/:repo/rules/branches/main` | 7 |
| Atomaton Runner | `label create` | 7 |
| Atomaton Runner | `workflow run` | 7 |
| Atomaton Runner | `api repos/:repo/issues/:n/labels` | 6 |
| Atomaton Runner | `api repos/:repo/git/matching-refs/heads/atomaton/issue-114` | 5 |
| Atomaton Runner | `api repos/:repo/compare/atomaton/issue-113...917ed6e07fd13c5abdccd93eaec7a1b3463b205e` | 4 |
| Atomaton Runner | `api repos/:repo/compare/main...8b2194c9711e3f7e0d926473d96e64de3e08878c` | 4 |
| Atomaton Runner | `api repos/:repo/issues/:n/labels/atomaton%2Fin-progress` | 4 |
| Atomaton Runner | `api repos/:repo/pulls/:n/comments` | 4 |
| Atomaton Runner | `api repos/:repo/pulls/:n/reviews` | 4 |
| Atomaton Runner | `issue close` | 2 |
| Atomaton Runner | `issue view` | 2 |
| Atomaton Runner | `pr create` | 2 |
| Atomaton Runner | `pr merge` | 2 |
| Atomaton Runner | `api repos/:repo/git/ref/heads/atomaton/issue-113` | 1 |
| Atomaton Runner | `api repos/:repo/git/refs` | 1 |
| Atomaton Runner | `api repos/:repo/git/refs/heads/atomaton/issue-113` | 1 |
| Atomaton Runner | `api repos/:repo/git/refs/heads/atomaton/issue-114` | 1 |
| Atomaton Runner | `api repos/:repo/issues/:n/labels/atomaton%2Fwaiting-for-person` | 1 |
| Atomaton Runner | `issue edit` | 1 |
| Atomaton Runner | `issue reopen` | 1 |
| **Atomaton Manual Comment** | (all) | 155 |
| Atomaton Manual Comment | `api graphql` | 40 |
| Atomaton Manual Comment | `api repos/:repo/issues/:n/comments` | 34 |
| Atomaton Manual Comment | `api repos/:repo/issues/:n` | 24 |
| Atomaton Manual Comment | `run list` | 17 |
| Atomaton Manual Comment | `api repos/:repo/collaborators/yuma-seno/permission` | 14 |
| Atomaton Manual Comment | `api repos/:repo/issues/comments/:n` | 4 |
| Atomaton Manual Comment | `label create` | 3 |
| Atomaton Manual Comment | `api rate_limit` | 2 |
| Atomaton Manual Comment | `api repos/:repo/actions/runs/:n` | 2 |
| Atomaton Manual Comment | `api repos/:repo/collaborators` | 2 |
| Atomaton Manual Comment | `issue list` | 2 |
| Atomaton Manual Comment | `issue view` | 2 |
| Atomaton Manual Comment | `workflow run` | 2 |
| Atomaton Manual Comment | `api repos/:repo/git/matching-refs/heads/atomaton/issue-113` | 1 |
| Atomaton Manual Comment | `api repos/:repo/git/ref/heads/atomaton/issue-113` | 1 |
| Atomaton Manual Comment | `api repos/:repo/issues/:n/labels` | 1 |
| Atomaton Manual Comment | `issue comment` | 1 |
| Atomaton Manual Comment | `issue create` | 1 |
| Atomaton Manual Comment | `issue edit` | 1 |
| Atomaton Manual Comment | `pr list` | 1 |
| **Atomaton Patrol** | (all) | 133 |
| Atomaton Patrol | `api repos/:repo/issues/:n/comments` | 27 |
| Atomaton Patrol | `api repos/:repo/actions/artifacts/:n/zip` | 26 |
| Atomaton Patrol | `api graphql` | 17 |
| Atomaton Patrol | `api repos/:repo/issues/:n` | 14 |
| Atomaton Patrol | `api rate_limit` | 11 |
| Atomaton Patrol | `api repos/:repo/actions/runs/:n` | 7 |
| Atomaton Patrol | `api repos/:repo/actions/artifacts` | 4 |
| Atomaton Patrol | `api repos/:repo/issues` | 4 |
| Atomaton Patrol | `run list` | 4 |
| Atomaton Patrol | `pr view` | 3 |
| Atomaton Patrol | `api repos/:repo/commits/8b2194c9711e3f7e0d926473d96e64de3e08878c/check-runs` | 2 |
| Atomaton Patrol | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 2 |
| Atomaton Patrol | `api repos/:repo/issues/:n/labels/atomaton%2Fin-progress` | 2 |
| Atomaton Patrol | `api repos/:repo/issues/comments` | 2 |
| Atomaton Patrol | `api repos/:repo/rules/branches/main` | 2 |
| Atomaton Patrol | `issue list` | 2 |
| Atomaton Patrol | `api repos/:repo/actions/runs` | 1 |
| Atomaton Patrol | `api repos/:repo/collaborators/yuma-seno/permission` | 1 |
| Atomaton Patrol | `api repos/:repo/issues/:n/labels` | 1 |
| Atomaton Patrol | `label create` | 1 |
| **Atomaton Validate PR** | (all) | 98 |
| Atomaton Validate PR | `api repos/:repo/issues/:n/comments` | 19 |
| Atomaton Validate PR | `api graphql` | 18 |
| Atomaton Validate PR | `run list` | 16 |
| Atomaton Validate PR | `api repos/:repo/issues/:n` | 9 |
| Atomaton Validate PR | `pr view` | 6 |
| Atomaton Validate PR | `api repos/:repo/commits/8b2194c9711e3f7e0d926473d96e64de3e08878c/check-runs` | 4 |
| Atomaton Validate PR | `api repos/:repo/commits/917ed6e07fd13c5abdccd93eaec7a1b3463b205e/check-runs` | 4 |
| Atomaton Validate PR | `workflow run` | 4 |
| Atomaton Validate PR | `api repos/:repo/actions/runs/:n` | 2 |
| Atomaton Validate PR | `api repos/:repo/actions/runs/:n/jobs` | 2 |
| Atomaton Validate PR | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 2 |
| Atomaton Validate PR | `api repos/:repo/check-runs` | 2 |
| Atomaton Validate PR | `api repos/:repo/check-runs/:n` | 2 |
| Atomaton Validate PR | `api repos/:repo/collaborators/yuma-seno/permission` | 2 |
| Atomaton Validate PR | `api repos/:repo/rules/branches/atomaton/issue-113` | 2 |
| Atomaton Validate PR | `api repos/:repo/rules/branches/main` | 2 |
| Atomaton Validate PR | `workflow view` | 2 |
| **Atomaton Check** | (all) | 32 |
| Atomaton Check | `api repos/:repo/issues/:n` | 7 |
| Atomaton Check | `api repos/:repo/issues/:n/comments` | 7 |
| Atomaton Check | `api graphql` | 4 |
| Atomaton Check | `api repos/:repo/collaborators/yuma-seno/permission` | 2 |
| Atomaton Check | `api repos/:repo/commits/:sha/branches-where-head` | 2 |
| Atomaton Check | `api repos/:repo/pulls/:n/files` | 2 |
| Atomaton Check | `pr view` | 2 |
| Atomaton Check | `run list` | 2 |
| Atomaton Check | `workflow run` | 2 |
| Atomaton Check | `api repos/:repo/commits/8b2194c9711e3f7e0d926473d96e64de3e08878c/check-runs` | 1 |
| Atomaton Check | `api repos/:repo/commits/917ed6e07fd13c5abdccd93eaec7a1b3463b205e/check-runs` | 1 |
| **Atomaton Entry** | (all) | 2 |
| Atomaton Entry | `api repos/:repo/issues/:n` | 2 |
| **Atomaton New Release** | (all) | 2 |
| Atomaton New Release | `api repos/:repo/releases/latest` | 1 |
| Atomaton New Release | `issue list` | 1 |

Total: 1490 calls.

### By hour

| hour (UTC) | runs | calls | 304 | by workflow |
| --- | --- | --- | --- | --- |
| 2026-12-31 03:00 | 3 | 46 | 0 | Atomaton Patrol: 44, Atomaton New Release: 2 |
| 2026-12-31 04:00 | 3 | 47 | 0 | Atomaton Patrol: 45, Atomaton New Release: 2 |
| 2026-12-31 05:00 | 3 | 45 | 0 | Atomaton Patrol: 43, Atomaton New Release: 2 |
| 2026-12-31 06:00 | 10 | 156 | 7 | Atomaton Patrol: 56, Atomaton Validate PR: 57, Atomaton PR Closed: 13, Atomaton Check: 7, Atomaton Deploy Entry: 0, Atomaton Update: 19, Atomaton New Release: 4 |
| 2026-12-31 07:00 | 17 | 1137 | 184 | Atomaton Patrol: 44, Atomaton New Release: 2, Atomaton Entry: 1, Atomaton Manual Comment: 141, Atomaton Validate PR: 98, Atomaton Check: 32, Atomaton Runner: 819 |
| 2026-12-31 08:00 | 7 | 399 | 98 | Atomaton Patrol: 133, Atomaton Runner: 249, Atomaton New Release: 2, Atomaton Entry: 1, Atomaton Manual Comment: 14 |

### Quotas by hour

Lowest `remaining` / `limit` GitHub returned in the hour. Jobs read it now and then, not after every call, so the real low can be lower. `unknown`: not read in that hour. A quota is shared by everything that uses its token, so figures of two repositories are not to be added.

| hour (UTC) | github.token core | github.token graphql | github.token search | github.token code_search | ATOMATON_UPDATE_TOKEN core | ATOMATON_UPDATE_TOKEN graphql |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-31 03:00 | 4992 / 5000 | 4997 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2026-12-31 04:00 | 4986 / 5000 | 4994 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2026-12-31 05:00 | 4993 / 5000 | 4997 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2026-12-31 06:00 | 4940 / 5000 | 4986 / 5000 | 30 / 30 | 10 / 10 | 4980 / 5000 | 4932 / 5000 |
| 2026-12-31 07:00 | 4855 / 5000 | 4843 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2026-12-31 08:00 | 4759 / 5000 | 4786 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |

### By run (latest 20)

| run | workflow / job | endpoint | calls | 304 | core.used Δ | graphql.used Δ |
| --- | --- | --- | --- | --- | --- | --- |
| **52925205855#1** |  |  | 141 | 28 | 26 | 37 |
| 52925205855 | Atomaton Manual Comment / parse | `run list` | 4 |  |  |  |
| 52925205855 | Atomaton Manual Comment / parse | `api repos/:repo/collaborators/yuma-seno/permission` | 3 |  |  |  |
| 52925205855 | Atomaton Manual Comment / parse | `api repos/:repo/issues/:n/comments` | 3 |  |  |  |
| 52925205855 | Atomaton Manual Comment / parse | `api repos/:repo/issues/:n` | 2 |  |  |  |
| 52925205855 | Atomaton Manual Comment / parse | `api graphql` | 1 |  |  |  |
| 52925205855 | Atomaton Manual Comment / parse | `api repos/:repo/issues/comments/:n` | 1 |  |  |  |
| 52925205855 | Atomaton Manual Comment / run | `api graphql` | 38 |  |  |  |
| 52925205855 | Atomaton Manual Comment / run | `api repos/:repo/issues/:n/comments` | 28 |  |  |  |
| 52925205855 | Atomaton Manual Comment / run | `api repos/:repo/issues/:n` | 20 |  |  |  |
| 52925205855 | Atomaton Manual Comment / run | `run list` | 9 |  |  |  |
| 52925205855 | Atomaton Manual Comment / run | `api repos/:repo/collaborators/yuma-seno/permission` | 8 |  |  |  |
| 52925205855 | Atomaton Manual Comment / run | `label create` | 3 |  |  |  |
| 52925205855 | Atomaton Manual Comment / run | `api rate_limit` | 2 |  |  |  |
| 52925205855 | Atomaton Manual Comment / run | `api repos/:repo/actions/runs/:n` | 2 |  |  |  |
| 52925205855 | Atomaton Manual Comment / run | `api repos/:repo/collaborators` | 2 |  |  |  |
| 52925205855 | Atomaton Manual Comment / run | `api repos/:repo/issues/comments/:n` | 2 |  |  |  |
| 52925205855 | Atomaton Manual Comment / run | `issue list` | 2 |  |  |  |
| 52925205855 | Atomaton Manual Comment / run | `issue view` | 2 |  |  |  |
| 52925205855 | Atomaton Manual Comment / run | `workflow run` | 2 |  |  |  |
| 52925205855 | Atomaton Manual Comment / run | `api repos/:repo/git/matching-refs/heads/atomaton/issue-113` | 1 |  |  |  |
| 52925205855 | Atomaton Manual Comment / run | `api repos/:repo/git/ref/heads/atomaton/issue-113` | 1 |  |  |  |
| 52925205855 | Atomaton Manual Comment / run | `api repos/:repo/issues/:n/labels` | 1 |  |  |  |
| 52925205855 | Atomaton Manual Comment / run | `issue comment` | 1 |  |  |  |
| 52925205855 | Atomaton Manual Comment / run | `issue create` | 1 |  |  |  |
| 52925205855 | Atomaton Manual Comment / run | `issue edit` | 1 |  |  |  |
| 52925205855 | Atomaton Manual Comment / run | `pr list` | 1 |  |  |  |
| **52925543843#1** |  |  | 139 | 19 | 21 | 34 |
| 52925543843 | Atomaton Runner / run | `api graphql` | 60 |  |  |  |
| 52925543843 | Atomaton Runner / run | `api repos/:repo/issues/:n/comments` | 30 |  |  |  |
| 52925543843 | Atomaton Runner / run | `api repos/:repo/issues/:n` | 22 |  |  |  |
| 52925543843 | Atomaton Runner / run | `run list` | 8 |  |  |  |
| 52925543843 | Atomaton Runner / run | `api repos/:repo/issues/comments/:n` | 3 |  |  |  |
| 52925543843 | Atomaton Runner / run | `api rate_limit` | 2 |  |  |  |
| 52925543843 | Atomaton Runner / run | `api repos/:repo/collaborators/yuma-seno/permission` | 2 |  |  |  |
| 52925543843 | Atomaton Runner / run | `issue comment` | 2 |  |  |  |
| 52925543843 | Atomaton Runner / run | `api repos/:repo/collaborators` | 1 |  |  |  |
| 52925543843 | Atomaton Runner / run | `api repos/:repo/git/matching-refs/heads/atomaton/issue-113` | 1 |  |  |  |
| 52925543843 | Atomaton Runner / run | `api repos/:repo/git/matching-refs/heads/atomaton/issue-114` | 1 |  |  |  |
| 52925543843 | Atomaton Runner / run | `api repos/:repo/issues/:n/labels` | 1 |  |  |  |
| 52925543843 | Atomaton Runner / run | `api repos/:repo/issues/:n/labels/atomaton%2Fin-progress` | 1 |  |  |  |
| 52925543843 | Atomaton Runner / run | `api repos/:repo/pulls` | 1 |  |  |  |
| 52925543843 | Atomaton Runner / run | `issue close` | 1 |  |  |  |
| 52925543843 | Atomaton Runner / run | `label create` | 1 |  |  |  |
| 52925543843 | Atomaton Runner / run | `pr list` | 1 |  |  |  |
| 52925543843 | Atomaton Runner / run | `workflow run` | 1 |  |  |  |
| **52925750267#1** |  |  | 132 | 23 | 11 | 27 |
| 52925750267 | Atomaton Runner / run | `api graphql` | 44 |  |  |  |
| 52925750267 | Atomaton Runner / run | `api repos/:repo/issues/:n/comments` | 29 |  |  |  |
| 52925750267 | Atomaton Runner / run | `api repos/:repo/issues/:n` | 25 |  |  |  |
| 52925750267 | Atomaton Runner / run | `api repos/:repo/collaborators/yuma-seno/permission` | 8 |  |  |  |
| 52925750267 | Atomaton Runner / run | `run list` | 8 |  |  |  |
| 52925750267 | Atomaton Runner / run | `api repos/:repo/issues/comments/:n` | 3 |  |  |  |
| 52925750267 | Atomaton Runner / run | `api rate_limit` | 2 |  |  |  |
| 52925750267 | Atomaton Runner / run | `api repos/:repo/actions/runs/:n` | 2 |  |  |  |
| 52925750267 | Atomaton Runner / run | `api repos/:repo/collaborators` | 2 |  |  |  |
| 52925750267 | Atomaton Runner / run | `issue comment` | 2 |  |  |  |
| 52925750267 | Atomaton Runner / run | `api repos/:repo/git/matching-refs/heads/atomaton/issue-113` | 1 |  |  |  |
| 52925750267 | Atomaton Runner / run | `api repos/:repo/git/ref/heads/atomaton/issue-113` | 1 |  |  |  |
| 52925750267 | Atomaton Runner / run | `issue edit` | 1 |  |  |  |
| 52925750267 | Atomaton Runner / run | `issue reopen` | 1 |  |  |  |
| 52925750267 | Atomaton Runner / run | `label create` | 1 |  |  |  |
| 52925750267 | Atomaton Runner / run | `pr list` | 1 |  |  |  |
| 52925750267 | Atomaton Runner / run | `workflow run` | 1 |  |  |  |
| **52926280874#1** |  |  | 8 | 1 |  |  |
| 52926280874 | Atomaton Validate PR / validate | `api repos/:repo/commits/917ed6e07fd13c5abdccd93eaec7a1b3463b205e/check-runs` | 2 |  |  |  |
| 52926280874 | Atomaton Validate PR / validate | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 1 |  |  |  |
| 52926280874 | Atomaton Validate PR / validate | `api repos/:repo/check-runs` | 1 |  |  |  |
| 52926280874 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/atomaton/issue-113` | 1 |  |  |  |
| 52926280874 | Atomaton Validate PR / validate | `pr view` | 1 |  |  |  |
| 52926280874 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
| 52926280874 | Atomaton Validate PR / validate | `workflow view` | 1 |  |  |  |
| **52925982034#1** |  |  | 139 | 20 | 23 | 21 |
| 52925982034 | Atomaton Runner / run | `api graphql` | 49 |  |  |  |
| 52925982034 | Atomaton Runner / run | `api repos/:repo/issues/:n/comments` | 28 |  |  |  |
| 52925982034 | Atomaton Runner / run | `api repos/:repo/issues/:n` | 24 |  |  |  |
| 52925982034 | Atomaton Runner / run | `run list` | 9 |  |  |  |
| 52925982034 | Atomaton Runner / run | `api repos/:repo/issues/comments/:n` | 4 |  |  |  |
| 52925982034 | Atomaton Runner / run | `api repos/:repo/git/matching-refs/heads/atomaton/issue-113` | 3 |  |  |  |
| 52925982034 | Atomaton Runner / run | `api repos/:repo/pulls` | 3 |  |  |  |
| 52925982034 | Atomaton Runner / run | `api rate_limit` | 2 |  |  |  |
| 52925982034 | Atomaton Runner / run | `api repos/:repo/actions/runs/:n` | 2 |  |  |  |
| 52925982034 | Atomaton Runner / run | `api repos/:repo/collaborators` | 2 |  |  |  |
| 52925982034 | Atomaton Runner / run | `api repos/:repo/collaborators/yuma-seno/permission` | 2 |  |  |  |
| 52925982034 | Atomaton Runner / run | `api repos/:repo/git/matching-refs/heads/atomaton/issue-114` | 2 |  |  |  |
| 52925982034 | Atomaton Runner / run | `pr list` | 2 |  |  |  |
| 52925982034 | Atomaton Runner / run | `api repos/:repo/git/refs` | 1 |  |  |  |
| 52925982034 | Atomaton Runner / run | `api repos/:repo/issues/:n/labels` | 1 |  |  |  |
| 52925982034 | Atomaton Runner / run | `api repos/:repo/pulls/:n/files` | 1 |  |  |  |
| 52925982034 | Atomaton Runner / run | `issue comment` | 1 |  |  |  |
| 52925982034 | Atomaton Runner / run | `label create` | 1 |  |  |  |
| 52925982034 | Atomaton Runner / run | `pr create` | 1 |  |  |  |
| 52925982034 | Atomaton Runner / run | `workflow run` | 1 |  |  |  |
| **52926360209#1** |  |  | 18 | 0 |  |  |
| 52926360209 | Atomaton Check / atomaton-check | `api repos/:repo/commits/:sha/branches-where-head` | 1 |  |  |  |
| 52926360209 | Atomaton Check / atomaton-check | `api repos/:repo/issues/:n/comments` | 1 |  |  |  |
| 52926360209 | Atomaton Check / signal-validation | `api repos/:repo/issues/:n` | 4 |  |  |  |
| 52926360209 | Atomaton Check / signal-validation | `api graphql` | 3 |  |  |  |
| 52926360209 | Atomaton Check / signal-validation | `api repos/:repo/issues/:n/comments` | 3 |  |  |  |
| 52926360209 | Atomaton Check / signal-validation | `api repos/:repo/collaborators/yuma-seno/permission` | 1 |  |  |  |
| 52926360209 | Atomaton Check / signal-validation | `api repos/:repo/commits/917ed6e07fd13c5abdccd93eaec7a1b3463b205e/check-runs` | 1 |  |  |  |
| 52926360209 | Atomaton Check / signal-validation | `api repos/:repo/pulls/:n/files` | 1 |  |  |  |
| 52926360209 | Atomaton Check / signal-validation | `pr view` | 1 |  |  |  |
| 52926360209 | Atomaton Check / signal-validation | `run list` | 1 |  |  |  |
| 52926360209 | Atomaton Check / signal-validation | `workflow run` | 1 |  |  |  |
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
| **52926614120#1** |  |  | 178 | 32 | 33 | 20 |
| 52926614120 | Atomaton Runner / run | `api graphql` | 37 |  |  |  |
| 52926614120 | Atomaton Runner / run | `api repos/:repo/issues/:n/comments` | 36 |  |  |  |
| 52926614120 | Atomaton Runner / run | `api repos/:repo/issues/:n` | 32 |  |  |  |
| 52926614120 | Atomaton Runner / run | `pr view` | 12 |  |  |  |
| 52926614120 | Atomaton Runner / run | `run list` | 12 |  |  |  |
| 52926614120 | Atomaton Runner / run | `api repos/:repo/commits/917ed6e07fd13c5abdccd93eaec7a1b3463b205e/check-runs` | 7 |  |  |  |
| 52926614120 | Atomaton Runner / run | `api repos/:repo/rules/branches/atomaton/issue-113` | 7 |  |  |  |
| 52926614120 | Atomaton Runner / run | `api repos/:repo/actions/runs` | 4 |  |  |  |
| 52926614120 | Atomaton Runner / run | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 4 |  |  |  |
| 52926614120 | Atomaton Runner / run | `api repos/:repo/compare/atomaton/issue-113...917ed6e07fd13c5abdccd93eaec7a1b3463b205e` | 4 |  |  |  |
| 52926614120 | Atomaton Runner / run | `api repos/:repo/pulls/:n/files` | 4 |  |  |  |
| 52926614120 | Atomaton Runner / run | `api rate_limit` | 2 |  |  |  |
| 52926614120 | Atomaton Runner / run | `api repos/:repo/collaborators/yuma-seno/permission` | 2 |  |  |  |
| 52926614120 | Atomaton Runner / run | `api repos/:repo/pulls/:n` | 2 |  |  |  |
| 52926614120 | Atomaton Runner / run | `api repos/:repo/actions/runs/:n` | 1 |  |  |  |
| 52926614120 | Atomaton Runner / run | `api repos/:repo/collaborators` | 1 |  |  |  |
| 52926614120 | Atomaton Runner / run | `api repos/:repo/git/refs/heads/atomaton/issue-114` | 1 |  |  |  |
| 52926614120 | Atomaton Runner / run | `api repos/:repo/issues/:n/labels` | 1 |  |  |  |
| 52926614120 | Atomaton Runner / run | `api repos/:repo/issues/:n/labels/atomaton%2Fin-progress` | 1 |  |  |  |
| 52926614120 | Atomaton Runner / run | `api repos/:repo/issues/comments/:n` | 1 |  |  |  |
| 52926614120 | Atomaton Runner / run | `api repos/:repo/pulls` | 1 |  |  |  |
| 52926614120 | Atomaton Runner / run | `api repos/:repo/pulls/:n/comments` | 1 |  |  |  |
| 52926614120 | Atomaton Runner / run | `api repos/:repo/pulls/:n/reviews` | 1 |  |  |  |
| 52926614120 | Atomaton Runner / run | `label create` | 1 |  |  |  |
| 52926614120 | Atomaton Runner / run | `pr list` | 1 |  |  |  |
| 52926614120 | Atomaton Runner / run | `pr merge` | 1 |  |  |  |
| 52926614120 | Atomaton Runner / run | `workflow run` | 1 |  |  |  |
| **52926869165#1** |  |  | 131 | 19 | 21 | 22 |
| 52926869165 | Atomaton Runner / run | `api graphql` | 50 |  |  |  |
| 52926869165 | Atomaton Runner / run | `api repos/:repo/issues/:n/comments` | 29 |  |  |  |
| 52926869165 | Atomaton Runner / run | `api repos/:repo/issues/:n` | 21 |  |  |  |
| 52926869165 | Atomaton Runner / run | `run list` | 8 |  |  |  |
| 52926869165 | Atomaton Runner / run | `api repos/:repo/issues/comments/:n` | 3 |  |  |  |
| 52926869165 | Atomaton Runner / run | `api rate_limit` | 2 |  |  |  |
| 52926869165 | Atomaton Runner / run | `api repos/:repo/collaborators/yuma-seno/permission` | 2 |  |  |  |
| 52926869165 | Atomaton Runner / run | `api repos/:repo/git/matching-refs/heads/atomaton/issue-114` | 2 |  |  |  |
| 52926869165 | Atomaton Runner / run | `api repos/:repo/pulls/:n` | 2 |  |  |  |
| 52926869165 | Atomaton Runner / run | `issue comment` | 2 |  |  |  |
| 52926869165 | Atomaton Runner / run | `api repos/:repo/collaborators` | 1 |  |  |  |
| 52926869165 | Atomaton Runner / run | `api repos/:repo/git/matching-refs/heads/atomaton/issue-113` | 1 |  |  |  |
| 52926869165 | Atomaton Runner / run | `api repos/:repo/issues/:n/labels/atomaton%2Fin-progress` | 1 |  |  |  |
| 52926869165 | Atomaton Runner / run | `api repos/:repo/pulls` | 1 |  |  |  |
| 52926869165 | Atomaton Runner / run | `api repos/:repo/pulls/:n/comments` | 1 |  |  |  |
| 52926869165 | Atomaton Runner / run | `api repos/:repo/pulls/:n/reviews` | 1 |  |  |  |
| 52926869165 | Atomaton Runner / run | `issue close` | 1 |  |  |  |
| 52926869165 | Atomaton Runner / run | `issue view` | 1 |  |  |  |
| 52926869165 | Atomaton Runner / run | `pr list` | 1 |  |  |  |
| 52926869165 | Atomaton Runner / run | `workflow run` | 1 |  |  |  |
| **52927305094#1** |  |  | 8 | 1 |  |  |
| 52927305094 | Atomaton Validate PR / validate | `api repos/:repo/commits/8b2194c9711e3f7e0d926473d96e64de3e08878c/check-runs` | 2 |  |  |  |
| 52927305094 | Atomaton Validate PR / validate | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 1 |  |  |  |
| 52927305094 | Atomaton Validate PR / validate | `api repos/:repo/check-runs` | 1 |  |  |  |
| 52927305094 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 52927305094 | Atomaton Validate PR / validate | `pr view` | 1 |  |  |  |
| 52927305094 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
| 52927305094 | Atomaton Validate PR / validate | `workflow view` | 1 |  |  |  |
| **52927373333#1** |  |  | 14 | 0 |  |  |
| 52927373333 | Atomaton Check / atomaton-check | `api repos/:repo/commits/:sha/branches-where-head` | 1 |  |  |  |
| 52927373333 | Atomaton Check / atomaton-check | `api repos/:repo/issues/:n/comments` | 1 |  |  |  |
| 52927373333 | Atomaton Check / signal-validation | `api repos/:repo/issues/:n` | 3 |  |  |  |
| 52927373333 | Atomaton Check / signal-validation | `api repos/:repo/issues/:n/comments` | 2 |  |  |  |
| 52927373333 | Atomaton Check / signal-validation | `api graphql` | 1 |  |  |  |
| 52927373333 | Atomaton Check / signal-validation | `api repos/:repo/collaborators/yuma-seno/permission` | 1 |  |  |  |
| 52927373333 | Atomaton Check / signal-validation | `api repos/:repo/commits/8b2194c9711e3f7e0d926473d96e64de3e08878c/check-runs` | 1 |  |  |  |
| 52927373333 | Atomaton Check / signal-validation | `api repos/:repo/pulls/:n/files` | 1 |  |  |  |
| 52927373333 | Atomaton Check / signal-validation | `pr view` | 1 |  |  |  |
| 52927373333 | Atomaton Check / signal-validation | `run list` | 1 |  |  |  |
| 52927373333 | Atomaton Check / signal-validation | `workflow run` | 1 |  |  |  |
| **52927099046#1** |  |  | 100 | 23 | 17 | 17 |
| 52927099046 | Atomaton Runner / run | `api graphql` | 28 |  |  |  |
| 52927099046 | Atomaton Runner / run | `api repos/:repo/issues/:n/comments` | 22 |  |  |  |
| 52927099046 | Atomaton Runner / run | `api repos/:repo/issues/:n` | 17 |  |  |  |
| 52927099046 | Atomaton Runner / run | `run list` | 9 |  |  |  |
| 52927099046 | Atomaton Runner / run | `api repos/:repo/collaborators/yuma-seno/permission` | 7 |  |  |  |
| 52927099046 | Atomaton Runner / run | `api repos/:repo/issues/comments/:n` | 4 |  |  |  |
| 52927099046 | Atomaton Runner / run | `api rate_limit` | 2 |  |  |  |
| 52927099046 | Atomaton Runner / run | `api repos/:repo/actions/runs/:n` | 2 |  |  |  |
| 52927099046 | Atomaton Runner / run | `api repos/:repo/collaborators` | 2 |  |  |  |
| 52927099046 | Atomaton Runner / run | `api repos/:repo/git/matching-refs/heads/atomaton/issue-113` | 1 |  |  |  |
| 52927099046 | Atomaton Runner / run | `api repos/:repo/pulls` | 1 |  |  |  |
| 52927099046 | Atomaton Runner / run | `api repos/:repo/pulls/:n/files` | 1 |  |  |  |
| 52927099046 | Atomaton Runner / run | `issue comment` | 1 |  |  |  |
| 52927099046 | Atomaton Runner / run | `pr create` | 1 |  |  |  |
| 52927099046 | Atomaton Runner / run | `pr list` | 1 |  |  |  |
| 52927099046 | Atomaton Runner / run | `workflow run` | 1 |  |  |  |
| **52927489941#1** |  |  | 39 | 9 |  |  |
| 52927489941 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n/comments` | 9 |  |  |  |
| 52927489941 | Atomaton Validate PR / validate | `api graphql` | 8 |  |  |  |
| 52927489941 | Atomaton Validate PR / validate | `run list` | 8 |  |  |  |
| 52927489941 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n` | 4 |  |  |  |
| 52927489941 | Atomaton Validate PR / validate | `api repos/:repo/commits/8b2194c9711e3f7e0d926473d96e64de3e08878c/check-runs` | 2 |  |  |  |
| 52927489941 | Atomaton Validate PR / validate | `pr view` | 2 |  |  |  |
| 52927489941 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n` | 1 |  |  |  |
| 52927489941 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n/jobs` | 1 |  |  |  |
| 52927489941 | Atomaton Validate PR / validate | `api repos/:repo/check-runs/:n` | 1 |  |  |  |
| 52927489941 | Atomaton Validate PR / validate | `api repos/:repo/collaborators/yuma-seno/permission` | 1 |  |  |  |
| 52927489941 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 52927489941 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
| **52927849676#1** |  |  | 116 | 40 | 84 | 32 |
| 52927849676 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 52927849676 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 22 |  |  |  |
| 52927849676 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 52927849676 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 52927849676 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 52927849676 | Atomaton Patrol / patrol | `api repos/:repo/issues/:n/comments` | 27 |  |  |  |
| 52927849676 | Atomaton Patrol / patrol | `api repos/:repo/issues/:n` | 14 |  |  |  |
| 52927849676 | Atomaton Patrol / patrol | `api graphql` | 12 |  |  |  |
| 52927849676 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs/:n` | 7 |  |  |  |
| 52927849676 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 52927849676 | Atomaton Patrol / patrol | `run list` | 4 |  |  |  |
| 52927849676 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 52927849676 | Atomaton Patrol / patrol | `pr view` | 3 |  |  |  |
| 52927849676 | Atomaton Patrol / patrol | `api repos/:repo/commits/8b2194c9711e3f7e0d926473d96e64de3e08878c/check-runs` | 2 |  |  |  |
| 52927849676 | Atomaton Patrol / patrol | `api repos/:repo/issues/:n/labels/atomaton%2Fin-progress` | 2 |  |  |  |
| 52927849676 | Atomaton Patrol / patrol | `api repos/:repo/rules/branches/main` | 2 |  |  |  |
| 52927849676 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 52927849676 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 52927849676 | Atomaton Patrol / patrol | `api repos/:repo/collaborators/yuma-seno/permission` | 1 |  |  |  |
| 52927849676 | Atomaton Patrol / patrol | `api repos/:repo/issues/:n/labels` | 1 |  |  |  |
| 52927849676 | Atomaton Patrol / patrol | `label create` | 1 |  |  |  |
| 52927849676 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **52927588626#1** |  |  | 151 | 31 | 78 | 38 |
| 52927588626 | Atomaton Runner / run | `api repos/:repo/issues/:n/comments` | 31 |  |  |  |
| 52927588626 | Atomaton Runner / run | `api repos/:repo/issues/:n` | 26 |  |  |  |
| 52927588626 | Atomaton Runner / run | `api graphql` | 22 |  |  |  |
| 52927588626 | Atomaton Runner / run | `run list` | 12 |  |  |  |
| 52927588626 | Atomaton Runner / run | `pr view` | 11 |  |  |  |
| 52927588626 | Atomaton Runner / run | `api repos/:repo/commits/8b2194c9711e3f7e0d926473d96e64de3e08878c/check-runs` | 7 |  |  |  |
| 52927588626 | Atomaton Runner / run | `api repos/:repo/rules/branches/main` | 7 |  |  |  |
| 52927588626 | Atomaton Runner / run | `api repos/:repo/actions/runs` | 4 |  |  |  |
| 52927588626 | Atomaton Runner / run | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 4 |  |  |  |
| 52927588626 | Atomaton Runner / run | `api repos/:repo/compare/main...8b2194c9711e3f7e0d926473d96e64de3e08878c` | 4 |  |  |  |
| 52927588626 | Atomaton Runner / run | `api repos/:repo/pulls/:n/files` | 4 |  |  |  |
| 52927588626 | Atomaton Runner / run | `api repos/:repo/collaborators/yuma-seno/permission` | 3 |  |  |  |
| 52927588626 | Atomaton Runner / run | `api rate_limit` | 2 |  |  |  |
| 52927588626 | Atomaton Runner / run | `api repos/:repo/pulls/:n` | 2 |  |  |  |
| 52927588626 | Atomaton Runner / run | `api repos/:repo/actions/runs/:n` | 1 |  |  |  |
| 52927588626 | Atomaton Runner / run | `api repos/:repo/collaborators` | 1 |  |  |  |
| 52927588626 | Atomaton Runner / run | `api repos/:repo/git/refs/heads/atomaton/issue-113` | 1 |  |  |  |
| 52927588626 | Atomaton Runner / run | `api repos/:repo/issues/:n/labels` | 1 |  |  |  |
| 52927588626 | Atomaton Runner / run | `api repos/:repo/issues/comments/:n` | 1 |  |  |  |
| 52927588626 | Atomaton Runner / run | `api repos/:repo/pulls` | 1 |  |  |  |
| 52927588626 | Atomaton Runner / run | `api repos/:repo/pulls/:n/comments` | 1 |  |  |  |
| 52927588626 | Atomaton Runner / run | `api repos/:repo/pulls/:n/reviews` | 1 |  |  |  |
| 52927588626 | Atomaton Runner / run | `label create` | 1 |  |  |  |
| 52927588626 | Atomaton Runner / run | `pr list` | 1 |  |  |  |
| 52927588626 | Atomaton Runner / run | `pr merge` | 1 |  |  |  |
| 52927588626 | Atomaton Runner / run | `workflow run` | 1 |  |  |  |
| **52927901493#1** |  |  | 98 | 22 | 30 | 24 |
| 52927901493 | Atomaton Runner / run | `api graphql` | 27 |  |  |  |
| 52927901493 | Atomaton Runner / run | `api repos/:repo/issues/:n` | 17 |  |  |  |
| 52927901493 | Atomaton Runner / run | `api repos/:repo/issues/:n/comments` | 17 |  |  |  |
| 52927901493 | Atomaton Runner / run | `run list` | 8 |  |  |  |
| 52927901493 | Atomaton Runner / run | `api repos/:repo/collaborators/yuma-seno/permission` | 7 |  |  |  |
| 52927901493 | Atomaton Runner / run | `api repos/:repo/issues/comments/:n` | 3 |  |  |  |
| 52927901493 | Atomaton Runner / run | `api rate_limit` | 2 |  |  |  |
| 52927901493 | Atomaton Runner / run | `api repos/:repo/git/matching-refs/heads/atomaton/issue-113` | 2 |  |  |  |
| 52927901493 | Atomaton Runner / run | `api repos/:repo/issues/:n/labels` | 2 |  |  |  |
| 52927901493 | Atomaton Runner / run | `api repos/:repo/pulls/:n` | 2 |  |  |  |
| 52927901493 | Atomaton Runner / run | `label create` | 2 |  |  |  |
| 52927901493 | Atomaton Runner / run | `api repos/:repo/collaborators` | 1 |  |  |  |
| 52927901493 | Atomaton Runner / run | `api repos/:repo/issues/:n/labels/atomaton%2Fin-progress` | 1 |  |  |  |
| 52927901493 | Atomaton Runner / run | `api repos/:repo/issues/:n/labels/atomaton%2Fwaiting-for-person` | 1 |  |  |  |
| 52927901493 | Atomaton Runner / run | `api repos/:repo/pulls/:n/comments` | 1 |  |  |  |
| 52927901493 | Atomaton Runner / run | `api repos/:repo/pulls/:n/reviews` | 1 |  |  |  |
| 52927901493 | Atomaton Runner / run | `issue comment` | 1 |  |  |  |
| 52927901493 | Atomaton Runner / run | `issue view` | 1 |  |  |  |
| 52927901493 | Atomaton Runner / run | `pr list` | 1 |  |  |  |
| 52927901493 | Atomaton Runner / run | `pr view` | 1 |  |  |  |
| **52928897947#1** |  |  | 2 | 0 |  |  |
| 52928897947 | Atomaton New Release / notify | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 52928897947 | Atomaton New Release / notify | `issue list` | 1 |  |  |  |
| **52931910189#1** |  |  | 17 | 0 | 6 | 4 |
| 52931910189 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 52931910189 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 4 |  |  |  |
| 52931910189 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 52931910189 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 52931910189 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 52931910189 | Atomaton Patrol / dashboard | `api graphql` | 5 |  |  |  |
| 52931910189 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **52932251513#1** |  |  | 1 | 0 |  |  |
| 52932251513 | Atomaton Entry / route | `api repos/:repo/issues/:n` | 1 |  |  |  |
| **52932261347#1** |  |  | 14 | 5 |  |  |
| 52932261347 | Atomaton Manual Comment / parse | `run list` | 4 |  |  |  |
| 52932261347 | Atomaton Manual Comment / parse | `api repos/:repo/collaborators/yuma-seno/permission` | 3 |  |  |  |
| 52932261347 | Atomaton Manual Comment / parse | `api repos/:repo/issues/:n/comments` | 3 |  |  |  |
| 52932261347 | Atomaton Manual Comment / parse | `api repos/:repo/issues/:n` | 2 |  |  |  |
| 52932261347 | Atomaton Manual Comment / parse | `api graphql` | 1 |  |  |  |
| 52932261347 | Atomaton Manual Comment / parse | `api repos/:repo/issues/comments/:n` | 1 |  |  |  |
