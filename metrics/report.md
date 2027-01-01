# Agent metrics

Read from the sessions stored on this branch. Nothing here is recorded specially: every number is something the agents already wrote down while working.

Generated 2027-01-01.

A session appears in a dated window only if it recorded when its runs ended. Sessions from before run recording existed are counted under All time alone, so the dated windows are thinner than the project was — that gap closes as new sessions arrive, not by anything changing here.

## Runs

| window | runs | gave up | median seconds | longest | median round trips | median seconds each |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Last 7 days | 26 | 3.8% | 42 | 349 | 5 | 9.0 |
| Last 30 days | 51 | 2% | 30 | 391 | 5 | 7.5 |
| Last year | 61 | 3.3% | 40 | 3,201 | 5 | 7.7 |
| All time | 61 | 3.3% | 40 | 3,201 | 5 | 7.7 |

**Gave up** is every ending that is not `completed` — a ceiling reached, a person asking, a provider hanging up, a loop cut short. Each one is a mechanism deciding the run should not continue, which is worth watching whether or not it was right.

What is left over is not the same as work delivered. `completed` is the core saying its own loop ended rather than being stopped — it says nothing about whether the run produced a report. **Ran to an end without a report**, in each window below, is that question asked separately.

| ended because | runs |
| --- | ---: |
| `completed` | 59 |
| `stopped` | 2 |

## Last 7 days

17 sessions.

**Ran to an end without a report:** 6 of 16 sessions whose last run the core recorded as `completed` — 37.5%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**6,125,722 tokens** over 8 runs that reported them, **98.7% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**67.7% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 986,656 | 2,189,704 | 2,189,704 | 2,189,704 | 6,125,722 |
| messages per session | 28 | 75 | 77 | 77 | 607 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 7 | 41.2% |
| `engineer` | 6 | 35.3% |
| `atomaton` | 4 | 23.5% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 73 | 0 | 0 | 0% |
| `bash` | 38 | 4 | 0 | 10.5% |
| `grep` | 19 | 1 | 0 | 5.3% |
| `fetch` | 11 | 0 | 0 | 0% |
| `load_skill` | 11 | 0 | 0 | 0% |
| `get_issue_comments` | 9 | 0 | 0 | 0% |
| `check_merge_readiness` | 7 | 0 | 0 | 0% |
| `get_issue` | 7 | 0 | 0 | 0% |
| `commit_and_push` | 6 | 0 | 0 | 0% |
| `get_pr` | 6 | 0 | 0 | 0% |
| `launch_sub_agent` | 6 | 0 | 0 | 0% |
| `search_issues` | 6 | 0 | 0 | 0% |
| `create_pr` | 4 | 0 | 0 | 0% |
| `create_sub_issue` | 4 | 0 | 0 | 0% |
| `delegate` | 4 | 0 | 0 | 0% |
| `get_pr_reviews` | 4 | 0 | 0 | 0% |
| `list_prs` | 4 | 0 | 0 | 0% |
| `merge_pr` | 3 | 0 | 0 | 0% |
| `request_close_issue` | 3 | 0 | 0 | 0% |
| `get_issue_family` | 2 | 0 | 0 | 0% |
| `return_to_parent` | 2 | 0 | 0 | 0% |
| `update_pr` | 2 | 0 | 0 | 0% |
| `write` | 2 | 0 | 0 | 0% |
| `get_check_runs` | 1 | 0 | 0 | 0% |
| `get_pr_diff` | 1 | 0 | 0 | 0% |
| `list` | 1 | 0 | 0 | 0% |
| `list_issues` | 1 | 0 | 0 | 0% |
| `merge_base_into_branch` | 1 | 0 | 0 | 0% |
| `read_public_thread` | 1 | 0 | 0 | 0% |
| `search_public_issues` | 1 | 0 | 0 | 0% |
| `search_remote_code` | 1 | 1 | 0 | 100% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 33 | 86.8% |
| `edit` | 5 | 13.2% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 11 | 100% |

## Last 30 days

38 sessions.

**Ran to an end without a report:** 9 of 37 sessions whose last run the core recorded as `completed` — 24.3%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**13,218,209 tokens** over 25 runs that reported them, **98.4% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**79.3% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 218,757 | 1,383,298 | 2,189,704 | 2,189,704 | 13,218,209 |
| messages per session | 24 | 66 | 84 | 84 | 1,170 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 17 | 44.7% |
| `atomaton` | 10 | 26.3% |
| `engineer` | 10 | 26.3% |
| `architect` | 1 | 2.6% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 132 | 0 | 0 | 0% |
| `bash` | 72 | 5 | 2 | 6.9% |
| `grep` | 67 | 1 | 0 | 1.5% |
| `fetch` | 25 | 1 | 0 | 4% |
| `list` | 20 | 0 | 0 | 0% |
| `check_merge_readiness` | 17 | 0 | 0 | 0% |
| `get_pr` | 16 | 0 | 0 | 0% |
| `load_skill` | 16 | 0 | 0 | 0% |
| `get_issue_comments` | 15 | 0 | 0 | 0% |
| `commit_and_push` | 13 | 0 | 0 | 0% |
| `get_issue` | 12 | 0 | 0 | 0% |
| `create_pr` | 8 | 1 | 0 | 12.5% |
| `get_pr_reviews` | 8 | 0 | 0 | 0% |
| `get_check_runs` | 7 | 0 | 0 | 0% |
| `get_pr_diff` | 7 | 0 | 0 | 0% |
| `request_close_issue` | 7 | 0 | 0 | 0% |
| `launch_sub_agent` | 6 | 0 | 0 | 0% |
| `list_prs` | 6 | 0 | 0 | 0% |
| `merge_pr` | 6 | 0 | 0 | 0% |
| `search_issues` | 6 | 0 | 0 | 0% |
| `create_sub_issue` | 4 | 0 | 0 | 0% |
| `delegate` | 4 | 0 | 0 | 0% |
| `glob` | 4 | 0 | 0 | 0% |
| `list_pr_review_comments` | 4 | 0 | 0 | 0% |
| `edit` | 3 | 0 | 0 | 0% |
| `get_branch` | 3 | 0 | 0 | 0% |
| `delegate_readonly` | 2 | 0 | 0 | 0% |
| `get_issue_family` | 2 | 0 | 0 | 0% |
| `return_to_parent` | 2 | 0 | 0 | 0% |
| `update_pr` | 2 | 0 | 0 | 0% |
| `write` | 2 | 0 | 0 | 0% |
| `list_issues` | 1 | 0 | 0 | 0% |
| `merge_base_into_branch` | 1 | 0 | 0 | 0% |
| `read_public_thread` | 1 | 0 | 0 | 0% |
| `search_public_issues` | 1 | 0 | 0 | 0% |
| `search_remote_code` | 1 | 1 | 0 | 100% |
| `sync_branch` | 1 | 1 | 0 | 100% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 63 | 87.5% |
| `edit` | 8 | 11.1% |
| `search` | 1 | 1.4% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 15 | 93.8% |
| `web-search` | 1 | 6.3% |

## Last year

44 sessions.

**Ran to an end without a report:** 9 of 42 sessions whose last run the core recorded as `completed` — 21.4%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**17,890,432 tokens** over 31 runs that reported them, **98.3% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**80.8% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 353,028 | 1,297,961 | 2,189,704 | 2,189,704 | 17,890,432 |
| messages per session | 28 | 67 | 99 | 99 | 1,562 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 20 | 45.5% |
| `atomaton` | 13 | 29.5% |
| `engineer` | 10 | 22.7% |
| `architect` | 1 | 2.3% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 187 | 0 | 0 | 0% |
| `bash` | 122 | 9 | 8 | 7.4% |
| `grep` | 96 | 1 | 0 | 1% |
| `fetch` | 42 | 2 | 0 | 4.8% |
| `list` | 32 | 0 | 0 | 0% |
| `check_merge_readiness` | 21 | 0 | 0 | 0% |
| `get_pr` | 21 | 0 | 0 | 0% |
| `get_issue_comments` | 20 | 0 | 0 | 0% |
| `load_skill` | 20 | 0 | 0 | 0% |
| `commit_and_push` | 19 | 1 | 0 | 5.3% |
| `get_issue` | 12 | 0 | 0 | 0% |
| `get_pr_reviews` | 11 | 0 | 0 | 0% |
| `create_pr` | 10 | 1 | 0 | 10% |
| `get_check_runs` | 10 | 0 | 0 | 0% |
| `edit` | 8 | 0 | 0 | 0% |
| `get_pr_diff` | 8 | 0 | 0 | 0% |
| `request_close_issue` | 8 | 0 | 0 | 0% |
| `list_prs` | 7 | 0 | 0 | 0% |
| `glob` | 6 | 0 | 0 | 0% |
| `launch_sub_agent` | 6 | 0 | 0 | 0% |
| `merge_pr` | 6 | 0 | 0 | 0% |
| `search_issues` | 6 | 0 | 0 | 0% |
| `get_branch` | 5 | 0 | 0 | 0% |
| `list_pr_review_comments` | 5 | 0 | 0 | 0% |
| `create_sub_issue` | 4 | 0 | 0 | 0% |
| `delegate` | 4 | 0 | 0 | 0% |
| `write` | 4 | 0 | 0 | 0% |
| `delegate_readonly` | 3 | 0 | 0 | 0% |
| `get_issue_family` | 2 | 0 | 0 | 0% |
| `list_issues` | 2 | 0 | 0 | 0% |
| `return_to_parent` | 2 | 0 | 0 | 0% |
| `search_remote_code` | 2 | 2 | 0 | 100% |
| `update_pr` | 2 | 0 | 0 | 0% |
| `attach_file` | 1 | 1 | 0 | 100% |
| `create_root_issue` | 1 | 0 | 0 | 0% |
| `merge_base_into_branch` | 1 | 0 | 0 | 0% |
| `read_public_thread` | 1 | 0 | 0 | 0% |
| `search_code` | 1 | 0 | 0 | 0% |
| `search_public_issues` | 1 | 0 | 0 | 0% |
| `sync_branch` | 1 | 1 | 0 | 100% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 96 | 78.7% |
| `edit` | 10 | 8.2% |
| `search` | 8 | 6.6% |
| `open` | 4 | 3.3% |
| `verify` | 4 | 3.3% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 19 | 95% |
| `web-search` | 1 | 5% |

## All time

54 sessions.

**Ran to an end without a report:** 9 of 42 sessions whose last run the core recorded as `completed` — 21.4%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

Neither figure covers 10 sessions with no run record at all — without one, neither question can be asked. Everything from before atoma recorded its runs is in there.

**17,890,432 tokens** over 31 runs that reported them, **98.3% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**80.8% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 353,028 | 1,297,961 | 2,189,704 | 2,189,704 | 17,890,432 |
| messages per session | 21 | 66 | 99 | 99 | 1,612 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 30 | 55.6% |
| `atomaton` | 13 | 24.1% |
| `engineer` | 10 | 18.5% |
| `architect` | 1 | 1.9% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 187 | 0 | 0 | 0% |
| `bash` | 122 | 9 | 8 | 7.4% |
| `grep` | 96 | 1 | 0 | 1% |
| `fetch` | 42 | 2 | 0 | 4.8% |
| `list` | 32 | 0 | 0 | 0% |
| `check_merge_readiness` | 21 | 0 | 0 | 0% |
| `get_pr` | 21 | 0 | 0 | 0% |
| `get_issue_comments` | 20 | 0 | 0 | 0% |
| `load_skill` | 20 | 0 | 0 | 0% |
| `commit_and_push` | 19 | 1 | 0 | 5.3% |
| `get_issue` | 12 | 0 | 0 | 0% |
| `get_pr_reviews` | 11 | 0 | 0 | 0% |
| `create_pr` | 10 | 1 | 0 | 10% |
| `get_check_runs` | 10 | 0 | 0 | 0% |
| `edit` | 8 | 0 | 0 | 0% |
| `get_pr_diff` | 8 | 0 | 0 | 0% |
| `request_close_issue` | 8 | 0 | 0 | 0% |
| `list_prs` | 7 | 0 | 0 | 0% |
| `glob` | 6 | 0 | 0 | 0% |
| `launch_sub_agent` | 6 | 0 | 0 | 0% |
| `merge_pr` | 6 | 0 | 0 | 0% |
| `search_issues` | 6 | 0 | 0 | 0% |
| `get_branch` | 5 | 0 | 0 | 0% |
| `list_pr_review_comments` | 5 | 0 | 0 | 0% |
| `create_sub_issue` | 4 | 0 | 0 | 0% |
| `delegate` | 4 | 0 | 0 | 0% |
| `write` | 4 | 0 | 0 | 0% |
| `delegate_readonly` | 3 | 0 | 0 | 0% |
| `get_issue_family` | 2 | 0 | 0 | 0% |
| `list_issues` | 2 | 0 | 0 | 0% |
| `return_to_parent` | 2 | 0 | 0 | 0% |
| `search_remote_code` | 2 | 2 | 0 | 100% |
| `update_pr` | 2 | 0 | 0 | 0% |
| `attach_file` | 1 | 1 | 0 | 100% |
| `create_root_issue` | 1 | 0 | 0 | 0% |
| `merge_base_into_branch` | 1 | 0 | 0 | 0% |
| `read_public_thread` | 1 | 0 | 0 | 0% |
| `search_code` | 1 | 0 | 0 | 0% |
| `search_public_issues` | 1 | 0 | 0 | 0% |
| `sync_branch` | 1 | 1 | 0 | 100% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 96 | 78.7% |
| `edit` | 10 | 8.2% |
| `search` | 8 | 6.6% |
| `open` | 4 | 3.3% |
| `verify` | 4 | 3.3% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 19 | 95% |
| `web-search` | 1 | 5% |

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
| `atomaton-github-mcp/check_merge_readiness` | 7 | 62 | 8.9 | `api repos/:repo/actions/runs` 7, `api repos/:repo/actions/workflows/atomaton-check.yml/runs` 7, `api repos/:repo/issues/:n/comments` 7, `api repos/:repo/pulls/:n/files` 7, `pr view` 7, `api graphql` 6, `api repos/:repo/rules/branches/main` 5, `api repos/:repo/commits/8fb4927e56057c960f9404aaaca3496f7e7a68eb/check-runs` 2, `api repos/:repo/compare/main...8fb4927e56057c960f9404aaaca3496f7e7a68eb` 2, `api repos/:repo/commits/0a4ff17a1a313cec81656042dfa0b88ed790c061/check-runs` 1, `api repos/:repo/commits/8b2194c9711e3f7e0d926473d96e64de3e08878c/check-runs` 1, `api repos/:repo/commits/917ed6e07fd13c5abdccd93eaec7a1b3463b205e/check-runs` 1, `api repos/:repo/commits/9a4866d24357e29f9d27dac750efb9f32bdb577b/check-runs` 1, `api repos/:repo/commits/f76ae53a60cb2030587b26e9162907aa2f8e0473/check-runs` 1, `api repos/:repo/compare/atomaton/issue-113...917ed6e07fd13c5abdccd93eaec7a1b3463b205e` 1, `api repos/:repo/compare/atomaton/issue-121...f76ae53a60cb2030587b26e9162907aa2f8e0473` 1, `api repos/:repo/compare/main...0a4ff17a1a313cec81656042dfa0b88ed790c061` 1, `api repos/:repo/compare/main...8b2194c9711e3f7e0d926473d96e64de3e08878c` 1, `api repos/:repo/compare/main...9a4866d24357e29f9d27dac750efb9f32bdb577b` 1, `api repos/:repo/rules/branches/atomaton/issue-113` 1, `api repos/:repo/rules/branches/atomaton/issue-121` 1 |
| `atomaton-github-mcp/commit_and_push` | 5 | 58 | 11.6 | `api graphql` 15, `api repos/:repo/issues/:n/comments` 11, `api repos/:repo/issues/:n` 10, `pr list` 5, `api repos/:repo/collaborators/yuma-seno/permission` 3, `api repos/:repo/git/refs` 2, `api repos/:repo/pulls` 2, `api repos/:repo/pulls/:n/files` 2, `run list` 2, `workflow run` 2, `api repos/:repo/git/matching-refs/heads/atomaton/issue-113` 1, `api repos/:repo/git/matching-refs/heads/atomaton/issue-114` 1, `api repos/:repo/git/matching-refs/heads/atomaton/issue-121` 1, `api repos/:repo/git/matching-refs/heads/atomaton/issue-122` 1 |
| `atomaton-github-mcp/create_sub_issue` | 4 | 52 | 13.0 | `api graphql` 16, `api repos/:repo/issues/:n` 8, `api repos/:repo/issues/:n/comments` 8, `api repos/:repo/collaborators` 4, `api repos/:repo/collaborators/yuma-seno/permission` 4, `issue create` 4, `issue list` 4, `label create` 4 |
| `atomaton-github-mcp/get_issue_comments` | 7 | 26 | 3.7 | `api graphql` 19, `issue view` 7 |
| `atomaton-github-mcp/get_issue` | 4 | 17 | 4.3 | `api graphql` 13, `issue view` 4 |
| `atomaton-search-mcp/search_issues` | 4 | 15 | 3.8 | `api repos/:repo/issues` 7, `api repos/:repo/issues/:n/comments` 3, `api repos/:repo/issues/comments` 3, `api rate_limit` 2 |
| `atomaton-github-mcp/get_pr` | 9 | 9 | 1.0 | `pr view` 9 |
| `atomaton-github-mcp/update_pr` | 1 | 8 | 8.0 | `api repos/:repo/issues/:n` 3, `api repos/:repo/issues/:n/comments` 2, `api repos/:repo/collaborators` 1, `pr edit` 1, `pr view` 1 |
| `atomaton-github-mcp/get_pr_reviews` | 6 | 6 | 1.0 | `pr view` 6 |
| `atomaton-github-mcp/list_prs` | 3 | 6 | 2.0 | `api graphql` 3, `pr list` 3 |
| `atomaton-github-mcp/merge_base_into_branch` | 1 | 6 | 6.0 | `api graphql` 3, `api repos/:repo/collaborators/yuma-seno/permission` 1, `api repos/:repo/issues/:n` 1, `api repos/:repo/issues/:n/comments` 1 |
| `atomaton-github-mcp/get_pr_diff` | 3 | 3 | 1.0 | `api repos/:repo/pulls/:n` 3 |
| `atomaton-github-mcp/get_check_runs` | 1 | 1 | 1.0 | `api repos/:repo/commits/9a4866d24357e29f9d27dac750efb9f32bdb577b/check-runs` 1 |
| `atomaton-github-mcp/list_issues` | 1 | 1 | 1.0 | `issue list` 1 |
| `atomaton-files-mcp/read` | 233 | 0 | 0.0 |  |
| `atomaton-files-mcp/read@untrusted` | 41 | 0 | 0.0 |  |
| `atomaton-shell-mcp/bash@untrusted` | 30 | 0 | 0.0 |  |
| `atomaton-files-mcp/grep` | 17 | 0 | 0.0 |  |
| `atomaton-files-mcp/grep@untrusted` | 9 | 0 | 0.0 |  |
| `atomaton-web-mcp/fetch` | 8 | 0 | 0.0 |  |
| `atomaton-files-mcp/list@untrusted` | 7 | 0 | 0.0 |  |
| `atomaton-files-mcp/edit@untrusted` | 5 | 0 | 0.0 |  |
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
| **Atomaton Validate PR** | (all) | 83 |
| Atomaton Validate PR | `api repos/:repo/issues/:n/comments` | 15 |
| Atomaton Validate PR | `release download` | 12 |
| Atomaton Validate PR | `pr view` | 10 |
| Atomaton Validate PR | `api repos/:repo/issues/:n` | 5 |
| Atomaton Validate PR | `api repos/:repo/commits/9be7522352d8191a1043ca96287770b554e81617/check-runs` | 4 |
| Atomaton Validate PR | `api repos/:repo/commits/ad9c67da52c52ed926d24e7c763d5008bbdce143/check-runs` | 4 |
| Atomaton Validate PR | `api repos/:repo/rules/branches/main` | 4 |
| Atomaton Validate PR | `issue list` | 4 |
| Atomaton Validate PR | `run list` | 4 |
| Atomaton Validate PR | `api repos/:repo/actions/runs/:n` | 3 |
| Atomaton Validate PR | `workflow run` | 3 |
| Atomaton Validate PR | `api repos/:repo/actions/runs/:n/jobs` | 2 |
| Atomaton Validate PR | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 2 |
| Atomaton Validate PR | `api repos/:repo/check-runs` | 2 |
| Atomaton Validate PR | `api repos/:repo/check-runs/:n` | 2 |
| Atomaton Validate PR | `api repos/:repo/compare/870d809a9a33551cc52119ca8f8516b9ffc3f3e7...9be7522352d8191a1043ca96287770b554e81617` | 2 |
| Atomaton Validate PR | `api repos/:repo/compare/870d809a9a33551cc52119ca8f8516b9ffc3f3e7...ad9c67da52c52ed926d24e7c763d5008bbdce143` | 2 |
| Atomaton Validate PR | `workflow view` | 2 |
| Atomaton Validate PR | `api repos/:repo/commits/9be7522352d8191a1043ca96287770b554e81617/statuses` | 1 |
| **Atomaton Patrol** | (all) | 45 |
| Atomaton Patrol | `api rate_limit` | 14 |
| Atomaton Patrol | `api repos/:repo/issues` | 8 |
| Atomaton Patrol | `api graphql` | 5 |
| Atomaton Patrol | `api repos/:repo/actions/artifacts` | 4 |
| Atomaton Patrol | `api repos/:repo/actions/artifacts/:n/zip` | 4 |
| Atomaton Patrol | `issue list` | 4 |
| Atomaton Patrol | `api repos/:repo/actions/runs` | 2 |
| Atomaton Patrol | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 2 |
| Atomaton Patrol | `api repos/:repo/issues/comments` | 2 |

Total: 128 calls.

### By hour

| hour (UTC) | runs | calls | 304 | by workflow |
| --- | --- | --- | --- | --- |
| 2027-01-01 00:00 | 3 | 47 | 0 | Atomaton Patrol: 45, Atomaton New Release: 2 |
| 2027-01-01 01:00 | 3 | 41 | 0 | Atomaton Patrol: 39, Atomaton New Release: 2 |
| 2027-01-01 02:00 | 3 | 45 | 0 | Atomaton Patrol: 43, Atomaton New Release: 2 |
| 2027-01-01 03:00 | 3 | 46 | 0 | Atomaton Patrol: 44, Atomaton New Release: 2 |
| 2027-01-01 04:00 | 3 | 46 | 0 | Atomaton Patrol: 44, Atomaton New Release: 2 |
| 2027-01-01 05:00 | 5 | 108 | 15 | Atomaton Patrol: 25, Atomaton Validate PR: 83 |

### Quotas by hour

Lowest `remaining` / `limit` GitHub returned in the hour. Jobs read it now and then, not after every call, so the real low can be lower. `unknown`: not read in that hour. A quota is shared by everything that uses its token, so figures of two repositories are not to be added.

| hour (UTC) | github.token core | github.token graphql | github.token search | github.token code_search | ATOMATON_UPDATE_TOKEN core | ATOMATON_UPDATE_TOKEN graphql |
| --- | --- | --- | --- | --- | --- | --- |
| 2027-01-01 00:00 | 4993 / 5000 | 4998 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2027-01-01 01:00 | 4987 / 5000 | 4996 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2027-01-01 02:00 | 4993 / 5000 | 4997 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2027-01-01 03:00 | 4990 / 5000 | 4997 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2027-01-01 04:00 | 4991 / 5000 | 4997 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2027-01-01 05:00 | 4992 / 5000 | 4997 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |

### By run (latest 20)

| run | workflow / job | endpoint | calls | 304 | core.used Δ | graphql.used Δ |
| --- | --- | --- | --- | --- | --- | --- |
| **53059154088#1** |  |  | 19 | 0 | 3 | 1 |
| 53059154088 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53059154088 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53059154088 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53059154088 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 1 |  |  |  |
| 53059154088 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 53059154088 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53059154088 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53059154088 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53059154088 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53059154088 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **53061235281#1** |  |  | 2 | 0 |  |  |
| 53061235281 | Atomaton New Release / notify | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 53061235281 | Atomaton New Release / notify | `issue list` | 1 |  |  |  |
| **53064509495#1** |  |  | 26 | 0 | 5 | 1 |
| 53064509495 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53064509495 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53064509495 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53064509495 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53064509495 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 3 |  |  |  |
| 53064509495 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53064509495 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53064509495 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 53064509495 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53064509495 | Atomaton Patrol / dashboard | `api graphql` | 5 |  |  |  |
| 53064509495 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **53066154755#1** |  |  | 19 | 0 | 3 | 1 |
| 53066154755 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53066154755 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53066154755 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53066154755 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53066154755 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53066154755 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53066154755 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53066154755 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 1 |  |  |  |
| 53066154755 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 53066154755 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **53066856471#1** |  |  | 2 | 0 |  |  |
| 53066856471 | Atomaton New Release / notify | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 53066856471 | Atomaton New Release / notify | `issue list` | 1 |  |  |  |
| **53069612275#1** |  |  | 20 | 0 | 4 | 0 |
| 53069612275 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53069612275 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53069612275 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53069612275 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53069612275 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53069612275 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| 53069612275 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53069612275 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53069612275 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 2 |  |  |  |
| 53069612275 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| **53072949198#1** |  |  | 23 | 0 | 4 | 3 |
| 53072949198 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53072949198 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53072949198 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53072949198 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 53072949198 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53072949198 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53072949198 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53072949198 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53072949198 | Atomaton Patrol / dashboard | `api graphql` | 5 |  |  |  |
| 53072949198 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **53073879083#1** |  |  | 2 | 0 |  |  |
| 53073879083 | Atomaton New Release / notify | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 53073879083 | Atomaton New Release / notify | `issue list` | 1 |  |  |  |
| **53076363865#1** |  |  | 20 | 0 | 4 | 0 |
| 53076363865 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53076363865 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53076363865 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53076363865 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 2 |  |  |  |
| 53076363865 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 53076363865 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53076363865 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53076363865 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53076363865 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53076363865 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **53079440423#1** |  |  | 24 | 0 | 4 | -2 |
| 53079440423 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53079440423 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53079440423 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53079440423 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 1 |  |  |  |
| 53079440423 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 53079440423 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53079440423 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53079440423 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53079440423 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53079440423 | Atomaton Patrol / dashboard | `api graphql` | 5 |  |  |  |
| 53079440423 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **53080242174#1** |  |  | 2 | 0 |  |  |
| 53080242174 | Atomaton New Release / notify | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 53080242174 | Atomaton New Release / notify | `issue list` | 1 |  |  |  |
| **53082870236#1** |  |  | 20 | 0 | 4 | 0 |
| 53082870236 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53082870236 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53082870236 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53082870236 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 2 |  |  |  |
| 53082870236 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 53082870236 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53082870236 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53082870236 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53082870236 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53082870236 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **53085691346#1** |  |  | 24 | 0 | 4 | 2 |
| 53085691346 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53085691346 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53085691346 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53085691346 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 1 |  |  |  |
| 53085691346 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 53085691346 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53085691346 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53085691346 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53085691346 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53085691346 | Atomaton Patrol / dashboard | `api graphql` | 5 |  |  |  |
| 53085691346 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **53086378684#1** |  |  | 2 | 0 |  |  |
| 53086378684 | Atomaton New Release / notify | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 53086378684 | Atomaton New Release / notify | `issue list` | 1 |  |  |  |
| **53088826444#1** |  |  | 20 | 0 | 4 | 2 |
| 53088826444 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53088826444 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53088826444 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53088826444 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53088826444 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53088826444 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53088826444 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53088826444 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 2 |  |  |  |
| 53088826444 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 53088826444 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **53091804076#1** |  |  | 25 | 0 | 4 | 1 |
| 53091804076 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53091804076 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53091804076 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53091804076 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53091804076 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53091804076 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53091804076 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53091804076 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 2 |  |  |  |
| 53091804076 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 53091804076 | Atomaton Patrol / dashboard | `api graphql` | 5 |  |  |  |
| 53091804076 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **53092514961#1** |  |  | 14 | 1 |  |  |
| 53092514961 | Atomaton Validate PR / validate | `release download` | 3 |  |  |  |
| 53092514961 | Atomaton Validate PR / validate | `api repos/:repo/commits/9be7522352d8191a1043ca96287770b554e81617/check-runs` | 2 |  |  |  |
| 53092514961 | Atomaton Validate PR / validate | `pr view` | 2 |  |  |  |
| 53092514961 | Atomaton Validate PR / validate | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 1 |  |  |  |
| 53092514961 | Atomaton Validate PR / validate | `api repos/:repo/check-runs` | 1 |  |  |  |
| 53092514961 | Atomaton Validate PR / validate | `api repos/:repo/compare/870d809a9a33551cc52119ca8f8516b9ffc3f3e7...9be7522352d8191a1043ca96287770b554e81617` | 1 |  |  |  |
| 53092514961 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 53092514961 | Atomaton Validate PR / validate | `issue list` | 1 |  |  |  |
| 53092514961 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
| 53092514961 | Atomaton Validate PR / validate | `workflow view` | 1 |  |  |  |
| **53092743477#1** |  |  | 28 | 7 |  |  |
| 53092743477 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n/comments` | 9 |  |  |  |
| 53092743477 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n` | 3 |  |  |  |
| 53092743477 | Atomaton Validate PR / validate | `pr view` | 3 |  |  |  |
| 53092743477 | Atomaton Validate PR / validate | `release download` | 3 |  |  |  |
| 53092743477 | Atomaton Validate PR / validate | `api repos/:repo/commits/9be7522352d8191a1043ca96287770b554e81617/check-runs` | 2 |  |  |  |
| 53092743477 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n` | 1 |  |  |  |
| 53092743477 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n/jobs` | 1 |  |  |  |
| 53092743477 | Atomaton Validate PR / validate | `api repos/:repo/check-runs/:n` | 1 |  |  |  |
| 53092743477 | Atomaton Validate PR / validate | `api repos/:repo/commits/9be7522352d8191a1043ca96287770b554e81617/statuses` | 1 |  |  |  |
| 53092743477 | Atomaton Validate PR / validate | `api repos/:repo/compare/870d809a9a33551cc52119ca8f8516b9ffc3f3e7...9be7522352d8191a1043ca96287770b554e81617` | 1 |  |  |  |
| 53092743477 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 53092743477 | Atomaton Validate PR / validate | `issue list` | 1 |  |  |  |
| 53092743477 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
| **53093521281#1** |  |  | 14 | 1 |  |  |
| 53093521281 | Atomaton Validate PR / validate | `release download` | 3 |  |  |  |
| 53093521281 | Atomaton Validate PR / validate | `api repos/:repo/commits/ad9c67da52c52ed926d24e7c763d5008bbdce143/check-runs` | 2 |  |  |  |
| 53093521281 | Atomaton Validate PR / validate | `pr view` | 2 |  |  |  |
| 53093521281 | Atomaton Validate PR / validate | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 1 |  |  |  |
| 53093521281 | Atomaton Validate PR / validate | `api repos/:repo/check-runs` | 1 |  |  |  |
| 53093521281 | Atomaton Validate PR / validate | `api repos/:repo/compare/870d809a9a33551cc52119ca8f8516b9ffc3f3e7...ad9c67da52c52ed926d24e7c763d5008bbdce143` | 1 |  |  |  |
| 53093521281 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 53093521281 | Atomaton Validate PR / validate | `issue list` | 1 |  |  |  |
| 53093521281 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
| 53093521281 | Atomaton Validate PR / validate | `workflow view` | 1 |  |  |  |
| **53093763582#1** |  |  | 27 | 6 |  |  |
| 53093763582 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n/comments` | 6 |  |  |  |
| 53093763582 | Atomaton Validate PR / validate | `run list` | 4 |  |  |  |
| 53093763582 | Atomaton Validate PR / validate | `pr view` | 3 |  |  |  |
| 53093763582 | Atomaton Validate PR / validate | `release download` | 3 |  |  |  |
| 53093763582 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n` | 2 |  |  |  |
| 53093763582 | Atomaton Validate PR / validate | `api repos/:repo/commits/ad9c67da52c52ed926d24e7c763d5008bbdce143/check-runs` | 2 |  |  |  |
| 53093763582 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n` | 2 |  |  |  |
| 53093763582 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n/jobs` | 1 |  |  |  |
| 53093763582 | Atomaton Validate PR / validate | `api repos/:repo/check-runs/:n` | 1 |  |  |  |
| 53093763582 | Atomaton Validate PR / validate | `api repos/:repo/compare/870d809a9a33551cc52119ca8f8516b9ffc3f3e7...ad9c67da52c52ed926d24e7c763d5008bbdce143` | 1 |  |  |  |
| 53093763582 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 53093763582 | Atomaton Validate PR / validate | `issue list` | 1 |  |  |  |
