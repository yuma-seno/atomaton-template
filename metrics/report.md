# Agent metrics

Read from the sessions stored on this branch. Nothing here is recorded specially: every number is something the agents already wrote down while working.

Generated 2027-01-01.

A session appears in a dated window only if it recorded when its runs ended. Sessions from before run recording existed are counted under All time alone, so the dated windows are thinner than the project was — that gap closes as new sessions arrive, not by anything changing here.

## Runs

| window | runs | gave up | median seconds | longest | median round trips | median seconds each |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Last 7 days | 28 | 3.6% | 48 | 349 | 5 | 9.0 |
| Last 30 days | 51 | 2% | 30 | 349 | 5 | 7.3 |
| Last year | 63 | 3.2% | 42 | 3,201 | 5 | 7.7 |
| All time | 63 | 3.2% | 42 | 3,201 | 5 | 7.7 |

**Gave up** is every ending that is not `completed` — a ceiling reached, a person asking, a provider hanging up, a loop cut short. Each one is a mechanism deciding the run should not continue, which is worth watching whether or not it was right.

What is left over is not the same as work delivered. `completed` is the core saying its own loop ended rather than being stopped — it says nothing about whether the run produced a report. **Ran to an end without a report**, in each window below, is that question asked separately.

| ended because | runs |
| --- | ---: |
| `completed` | 61 |
| `stopped` | 2 |

## Last 7 days

19 sessions.

**Ran to an end without a report:** 7 of 18 sessions whose last run the core recorded as `completed` — 38.9%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**9,165,358 tokens** over 10 runs that reported them, **98.9% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**72.6% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 1,025,767 | 2,189,704 | 2,189,704 | 2,189,704 | 9,165,358 |
| messages per session | 42 | 75 | 77 | 77 | 719 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 8 | 42.1% |
| `engineer` | 7 | 36.8% |
| `atomaton` | 4 | 21.1% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 100 | 0 | 0 | 0% |
| `bash` | 53 | 6 | 0 | 11.3% |
| `grep` | 21 | 1 | 0 | 4.8% |
| `load_skill` | 13 | 0 | 0 | 0% |
| `fetch` | 11 | 0 | 0 | 0% |
| `get_issue_comments` | 10 | 0 | 0 | 0% |
| `check_merge_readiness` | 8 | 0 | 0 | 0% |
| `commit_and_push` | 7 | 0 | 0 | 0% |
| `get_issue` | 7 | 0 | 0 | 0% |
| `get_pr` | 7 | 0 | 0 | 0% |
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
| `get_pr_diff` | 2 | 0 | 0 | 0% |
| `return_to_parent` | 2 | 0 | 0 | 0% |
| `update_pr` | 2 | 0 | 0 | 0% |
| `write` | 2 | 0 | 0 | 0% |
| `get_check_runs` | 1 | 0 | 0 | 0% |
| `hand_off_after_ci` | 1 | 0 | 0 | 0% |
| `list` | 1 | 0 | 0 | 0% |
| `list_issues` | 1 | 0 | 0 | 0% |
| `merge_base_into_branch` | 1 | 0 | 0 | 0% |
| `read_public_thread` | 1 | 0 | 0 | 0% |
| `search_public_issues` | 1 | 0 | 0 | 0% |
| `search_remote_code` | 1 | 1 | 0 | 100% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 48 | 90.6% |
| `edit` | 5 | 9.4% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 13 | 100% |

## Last 30 days

38 sessions.

**Ran to an end without a report:** 10 of 37 sessions whose last run the core recorded as `completed` — 27%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**13,587,718 tokens** over 25 runs that reported them, **98.8% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**77.2% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 218,757 | 1,441,240 | 2,189,704 | 2,189,704 | 13,587,718 |
| messages per session | 24 | 61 | 77 | 77 | 1,138 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 16 | 42.1% |
| `engineer` | 11 | 28.9% |
| `atomaton` | 10 | 26.3% |
| `architect` | 1 | 2.6% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 128 | 0 | 0 | 0% |
| `bash` | 87 | 7 | 2 | 8% |
| `grep` | 49 | 1 | 0 | 2% |
| `fetch` | 17 | 1 | 0 | 5.9% |
| `load_skill` | 17 | 0 | 0 | 0% |
| `check_merge_readiness` | 16 | 0 | 0 | 0% |
| `commit_and_push` | 14 | 0 | 0 | 0% |
| `get_issue_comments` | 14 | 0 | 0 | 0% |
| `get_pr` | 14 | 0 | 0 | 0% |
| `get_issue` | 12 | 0 | 0 | 0% |
| `list` | 10 | 0 | 0 | 0% |
| `create_pr` | 8 | 1 | 0 | 12.5% |
| `request_close_issue` | 7 | 0 | 0 | 0% |
| `get_pr_reviews` | 6 | 0 | 0 | 0% |
| `launch_sub_agent` | 6 | 0 | 0 | 0% |
| `merge_pr` | 6 | 0 | 0 | 0% |
| `search_issues` | 6 | 0 | 0 | 0% |
| `create_sub_issue` | 4 | 0 | 0 | 0% |
| `delegate` | 4 | 0 | 0 | 0% |
| `get_pr_diff` | 4 | 0 | 0 | 0% |
| `glob` | 4 | 0 | 0 | 0% |
| `list_prs` | 4 | 0 | 0 | 0% |
| `edit` | 3 | 0 | 0 | 0% |
| `get_check_runs` | 3 | 0 | 0 | 0% |
| `get_issue_family` | 2 | 0 | 0 | 0% |
| `list_pr_review_comments` | 2 | 0 | 0 | 0% |
| `return_to_parent` | 2 | 0 | 0 | 0% |
| `update_pr` | 2 | 0 | 0 | 0% |
| `write` | 2 | 0 | 0 | 0% |
| `get_branch` | 1 | 0 | 0 | 0% |
| `hand_off_after_ci` | 1 | 0 | 0 | 0% |
| `list_issues` | 1 | 0 | 0 | 0% |
| `merge_base_into_branch` | 1 | 0 | 0 | 0% |
| `read_public_thread` | 1 | 0 | 0 | 0% |
| `search_public_issues` | 1 | 0 | 0 | 0% |
| `search_remote_code` | 1 | 1 | 0 | 100% |
| `sync_branch` | 1 | 1 | 0 | 100% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 78 | 89.7% |
| `edit` | 8 | 9.2% |
| `search` | 1 | 1.1% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 16 | 94.1% |
| `web-search` | 1 | 5.9% |

## Last year

46 sessions.

**Ran to an end without a report:** 10 of 44 sessions whose last run the core recorded as `completed` — 22.7%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**20,930,068 tokens** over 33 runs that reported them, **98.4% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**81.1% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 375,111 | 1,441,240 | 2,189,704 | 2,189,704 | 20,930,068 |
| messages per session | 32 | 67 | 99 | 99 | 1,674 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 21 | 45.7% |
| `atomaton` | 13 | 28.3% |
| `engineer` | 11 | 23.9% |
| `architect` | 1 | 2.2% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 214 | 0 | 0 | 0% |
| `bash` | 137 | 11 | 8 | 8% |
| `grep` | 98 | 1 | 0 | 1% |
| `fetch` | 42 | 2 | 0 | 4.8% |
| `list` | 32 | 0 | 0 | 0% |
| `check_merge_readiness` | 22 | 0 | 0 | 0% |
| `get_pr` | 22 | 0 | 0 | 0% |
| `load_skill` | 22 | 0 | 0 | 0% |
| `get_issue_comments` | 21 | 0 | 0 | 0% |
| `commit_and_push` | 20 | 1 | 0 | 5% |
| `get_issue` | 12 | 0 | 0 | 0% |
| `get_pr_reviews` | 11 | 0 | 0 | 0% |
| `create_pr` | 10 | 1 | 0 | 10% |
| `get_check_runs` | 10 | 0 | 0 | 0% |
| `get_pr_diff` | 9 | 0 | 0 | 0% |
| `edit` | 8 | 0 | 0 | 0% |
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
| `hand_off_after_ci` | 1 | 0 | 0 | 0% |
| `merge_base_into_branch` | 1 | 0 | 0 | 0% |
| `read_public_thread` | 1 | 0 | 0 | 0% |
| `search_code` | 1 | 0 | 0 | 0% |
| `search_public_issues` | 1 | 0 | 0 | 0% |
| `sync_branch` | 1 | 1 | 0 | 100% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 111 | 81% |
| `edit` | 10 | 7.3% |
| `search` | 8 | 5.8% |
| `open` | 4 | 2.9% |
| `verify` | 4 | 2.9% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 21 | 95.5% |
| `web-search` | 1 | 4.5% |

## All time

61 sessions.

**Ran to an end without a report:** 10 of 44 sessions whose last run the core recorded as `completed` — 22.7%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

Neither figure covers 15 sessions with no run record at all — without one, neither question can be asked. Everything from before atoma recorded its runs is in there.

**20,930,068 tokens** over 33 runs that reported them, **98.4% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**81.1% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 375,111 | 1,441,240 | 2,189,704 | 2,189,704 | 20,930,068 |
| messages per session | 19 | 66 | 99 | 99 | 1,749 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 36 | 59% |
| `atomaton` | 13 | 21.3% |
| `engineer` | 11 | 18% |
| `architect` | 1 | 1.6% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 214 | 0 | 0 | 0% |
| `bash` | 137 | 11 | 8 | 8% |
| `grep` | 98 | 1 | 0 | 1% |
| `fetch` | 42 | 2 | 0 | 4.8% |
| `list` | 32 | 0 | 0 | 0% |
| `check_merge_readiness` | 22 | 0 | 0 | 0% |
| `get_pr` | 22 | 0 | 0 | 0% |
| `load_skill` | 22 | 0 | 0 | 0% |
| `get_issue_comments` | 21 | 0 | 0 | 0% |
| `commit_and_push` | 20 | 1 | 0 | 5% |
| `get_issue` | 12 | 0 | 0 | 0% |
| `get_pr_reviews` | 11 | 0 | 0 | 0% |
| `create_pr` | 10 | 1 | 0 | 10% |
| `get_check_runs` | 10 | 0 | 0 | 0% |
| `get_pr_diff` | 9 | 0 | 0 | 0% |
| `edit` | 8 | 0 | 0 | 0% |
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
| `hand_off_after_ci` | 1 | 0 | 0 | 0% |
| `merge_base_into_branch` | 1 | 0 | 0 | 0% |
| `read_public_thread` | 1 | 0 | 0 | 0% |
| `search_code` | 1 | 0 | 0 | 0% |
| `search_public_issues` | 1 | 0 | 0 | 0% |
| `sync_branch` | 1 | 1 | 0 | 100% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 111 | 81% |
| `edit` | 10 | 7.3% |
| `search` | 8 | 5.8% |
| `open` | 4 | 2.9% |
| `verify` | 4 | 2.9% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 21 | 95.5% |
| `web-search` | 1 | 4.5% |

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
| `atomaton-github-mcp/check_merge_readiness` | 8 | 70 | 8.8 | `api repos/:repo/actions/runs` 8, `api repos/:repo/actions/workflows/atomaton-check.yml/runs` 8, `api repos/:repo/issues/:n/comments` 8, `api repos/:repo/pulls/:n/files` 8, `pr view` 8, `api graphql` 6, `api repos/:repo/rules/branches/main` 6, `api repos/:repo/commits/8fb4927e56057c960f9404aaaca3496f7e7a68eb/check-runs` 2, `api repos/:repo/compare/main...8fb4927e56057c960f9404aaaca3496f7e7a68eb` 2, `api repos/:repo/commits/0a4ff17a1a313cec81656042dfa0b88ed790c061/check-runs` 1, `api repos/:repo/commits/8b2194c9711e3f7e0d926473d96e64de3e08878c/check-runs` 1, `api repos/:repo/commits/917ed6e07fd13c5abdccd93eaec7a1b3463b205e/check-runs` 1, `api repos/:repo/commits/9a4866d24357e29f9d27dac750efb9f32bdb577b/check-runs` 1, `api repos/:repo/commits/ad9c67da52c52ed926d24e7c763d5008bbdce143/check-runs` 1, `api repos/:repo/commits/f76ae53a60cb2030587b26e9162907aa2f8e0473/check-runs` 1, `api repos/:repo/compare/atomaton/issue-113...917ed6e07fd13c5abdccd93eaec7a1b3463b205e` 1, `api repos/:repo/compare/atomaton/issue-121...f76ae53a60cb2030587b26e9162907aa2f8e0473` 1, `api repos/:repo/compare/main...0a4ff17a1a313cec81656042dfa0b88ed790c061` 1, `api repos/:repo/compare/main...8b2194c9711e3f7e0d926473d96e64de3e08878c` 1, `api repos/:repo/compare/main...9a4866d24357e29f9d27dac750efb9f32bdb577b` 1, `api repos/:repo/compare/main...ad9c67da52c52ed926d24e7c763d5008bbdce143` 1, `api repos/:repo/rules/branches/atomaton/issue-113` 1, `api repos/:repo/rules/branches/atomaton/issue-121` 1 |
| `atomaton-github-mcp/commit_and_push` | 6 | 69 | 11.5 | `api graphql` 15, `api repos/:repo/issues/:n` 14, `api repos/:repo/issues/:n/comments` 14, `pr list` 6, `api repos/:repo/collaborators/yuma-seno/permission` 3, `api repos/:repo/pulls/:n/files` 3, `run list` 3, `workflow run` 3, `api repos/:repo/git/refs` 2, `api repos/:repo/pulls` 2, `api repos/:repo/git/matching-refs/heads/atomaton/issue-113` 1, `api repos/:repo/git/matching-refs/heads/atomaton/issue-114` 1, `api repos/:repo/git/matching-refs/heads/atomaton/issue-121` 1, `api repos/:repo/git/matching-refs/heads/atomaton/issue-122` 1 |
| `atomaton-github-mcp/create_sub_issue` | 4 | 52 | 13.0 | `api graphql` 16, `api repos/:repo/issues/:n` 8, `api repos/:repo/issues/:n/comments` 8, `api repos/:repo/collaborators` 4, `api repos/:repo/collaborators/yuma-seno/permission` 4, `issue create` 4, `issue list` 4, `label create` 4 |
| `atomaton-search-mcp/search_issues` | 6 | 44 | 7.3 | `api repos/:repo/issues/:n/comments` 23, `api repos/:repo/issues` 11, `api repos/:repo/issues/:n` 4, `api rate_limit` 3, `api repos/:repo/issues/comments` 3 |
| `atomaton-github-mcp/get_issue_comments` | 9 | 32 | 3.6 | `api graphql` 23, `issue view` 9 |
| `atomaton-github-mcp/get_issue` | 7 | 26 | 3.7 | `api graphql` 19, `issue view` 7 |
| `atomaton-github-mcp/update_pr` | 2 | 16 | 8.0 | `api repos/:repo/issues/:n` 6, `api repos/:repo/issues/:n/comments` 4, `api repos/:repo/collaborators` 2, `pr edit` 2, `pr view` 2 |
| `atomaton-github-mcp/get_pr` | 10 | 10 | 1.0 | `pr view` 10 |
| `atomaton-github-mcp/list_prs` | 4 | 8 | 2.0 | `api graphql` 4, `pr list` 4 |
| `atomaton-github-mcp/get_pr_reviews` | 7 | 7 | 1.0 | `pr view` 7 |
| `atomaton-github-mcp/search_remote_code` | 1 | 7 | 7.0 | `api rate_limit` 4, `search code` 3 |
| `atomaton-github-mcp/merge_base_into_branch` | 1 | 6 | 6.0 | `api graphql` 3, `api repos/:repo/collaborators/yuma-seno/permission` 1, `api repos/:repo/issues/:n` 1, `api repos/:repo/issues/:n/comments` 1 |
| `atomaton-github-mcp/get_pr_diff` | 4 | 4 | 1.0 | `api repos/:repo/pulls/:n` 4 |
| `atomaton-github-public-mcp/read_public_thread` | 1 | 3 | 3.0 | `api repos/:repo/issues/:n` 1, `api repos/:repo/issues/:n/comments` 1, `api repos/:repo/pulls/:n/reviews` 1 |
| `atomaton-github-public-mcp/search_public_issues` | 1 | 2 | 2.0 | `api rate_limit` 1, `api search/issues` 1 |
| `atomaton-github-mcp/get_check_runs` | 1 | 1 | 1.0 | `api repos/:repo/commits/9a4866d24357e29f9d27dac750efb9f32bdb577b/check-runs` 1 |
| `atomaton-github-mcp/list_issues` | 1 | 1 | 1.0 | `issue list` 1 |
| `atomaton-files-mcp/read` | 286 | 0 | 0.0 |  |
| `atomaton-shell-mcp/bash@untrusted` | 65 | 0 | 0.0 |  |
| `atomaton-files-mcp/read@untrusted` | 53 | 0 | 0.0 |  |
| `atomaton-files-mcp/grep` | 31 | 0 | 0.0 |  |
| `atomaton-web-mcp/fetch` | 11 | 0 | 0.0 |  |
| `atomaton-files-mcp/grep@untrusted` | 9 | 0 | 0.0 |  |
| `atomaton-files-mcp/list@untrusted` | 7 | 0 | 0.0 |  |
| `atomaton-files-mcp/edit@untrusted` | 5 | 0 | 0.0 |  |
| `atomaton-delegate-mcp/delegate` | 4 | 0 | 0.0 |  |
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
| **Atomaton Validate PR** | (all) | 136 |
| Atomaton Validate PR | `api repos/:repo/issues/:n/comments` | 31 |
| Atomaton Validate PR | `release download` | 15 |
| Atomaton Validate PR | `pr view` | 13 |
| Atomaton Validate PR | `run list` | 12 |
| Atomaton Validate PR | `api repos/:repo/issues/:n` | 8 |
| Atomaton Validate PR | `api repos/:repo/commits/c59c4f84c69ceb386d8b491fb5065c463a0445c4/check-runs` | 7 |
| Atomaton Validate PR | `api graphql` | 6 |
| Atomaton Validate PR | `api repos/:repo/actions/runs/:n` | 5 |
| Atomaton Validate PR | `api repos/:repo/rules/branches/main` | 5 |
| Atomaton Validate PR | `issue list` | 5 |
| Atomaton Validate PR | `api repos/:repo/commits/bc683388623cf2fc86ca6a6ca317f4e1838aa627/check-runs` | 4 |
| Atomaton Validate PR | `workflow run` | 4 |
| Atomaton Validate PR | `api repos/:repo/actions/runs/:n/jobs` | 3 |
| Atomaton Validate PR | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 3 |
| Atomaton Validate PR | `api repos/:repo/check-runs/:n` | 3 |
| Atomaton Validate PR | `api repos/:repo/compare/1ddb21638250a7b7b8566ea92518b78bb4447b02...c59c4f84c69ceb386d8b491fb5065c463a0445c4` | 3 |
| Atomaton Validate PR | `api repos/:repo/check-runs` | 2 |
| Atomaton Validate PR | `api repos/:repo/commits/c59c4f84c69ceb386d8b491fb5065c463a0445c4/statuses` | 2 |
| Atomaton Validate PR | `api repos/:repo/compare/1ddb21638250a7b7b8566ea92518b78bb4447b02...bc683388623cf2fc86ca6a6ca317f4e1838aa627` | 2 |
| Atomaton Validate PR | `workflow view` | 2 |
| Atomaton Validate PR | `api repos/:repo/commits/bc683388623cf2fc86ca6a6ca317f4e1838aa627/statuses` | 1 |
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

Total: 170 calls.

### By hour

| hour (UTC) | runs | calls | 304 | by workflow |
| --- | --- | --- | --- | --- |
| 2027-01-01 07:00 | 3 | 47 | 0 | Atomaton Patrol: 45, Atomaton New Release: 2 |
| 2027-01-01 08:00 | 3 | 45 | 0 | Atomaton Patrol: 43, Atomaton New Release: 2 |
| 2027-01-01 09:00 | 3 | 46 | 0 | Atomaton Patrol: 44, Atomaton New Release: 2 |
| 2027-01-01 10:00 | 3 | 47 | 0 | Atomaton Patrol: 45, Atomaton New Release: 2 |
| 2027-01-01 11:00 | 3 | 45 | 0 | Atomaton Patrol: 43, Atomaton New Release: 2 |
| 2027-01-01 12:00 | 6 | 150 | 31 | Atomaton Patrol: 14, Atomaton Validate PR: 136 |

### Quotas by hour

Lowest `remaining` / `limit` GitHub returned in the hour. Jobs read it now and then, not after every call, so the real low can be lower. `unknown`: not read in that hour. A quota is shared by everything that uses its token, so figures of two repositories are not to be added.

| hour (UTC) | github.token core | github.token graphql | github.token search | github.token code_search | ATOMATON_UPDATE_TOKEN core | ATOMATON_UPDATE_TOKEN graphql |
| --- | --- | --- | --- | --- | --- | --- |
| 2027-01-01 07:00 | 4991 / 5000 | 4997 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2027-01-01 08:00 | 4989 / 5000 | 4993 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2027-01-01 09:00 | 4990 / 5000 | 4997 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2027-01-01 10:00 | 4994 / 5000 | 4997 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2027-01-01 11:00 | 4987 / 5000 | 4999 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2027-01-01 12:00 | 4997 / 5000 | 4998 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |

### By run (latest 20)

| run | workflow / job | endpoint | calls | 304 | core.used Δ | graphql.used Δ |
| --- | --- | --- | --- | --- | --- | --- |
| **53104802757#1** |  |  | 2 | 0 |  |  |
| 53104802757 | Atomaton New Release / notify | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 53104802757 | Atomaton New Release / notify | `issue list` | 1 |  |  |  |
| **53107242232#1** |  |  | 20 | 0 | 4 | 2 |
| 53107242232 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53107242232 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53107242232 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53107242232 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53107242232 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53107242232 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53107242232 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53107242232 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 2 |  |  |  |
| 53107242232 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 53107242232 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **53110322215#1** |  |  | 23 | 0 | 4 | 5 |
| 53110322215 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53110322215 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53110322215 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53110322215 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 53110322215 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53110322215 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53110322215 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53110322215 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53110322215 | Atomaton Patrol / dashboard | `api graphql` | 5 |  |  |  |
| 53110322215 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **53111154840#1** |  |  | 2 | 0 |  |  |
| 53111154840 | Atomaton New Release / notify | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 53111154840 | Atomaton New Release / notify | `issue list` | 1 |  |  |  |
| **53113533377#1** |  |  | 20 | 0 | 5 | 0 |
| 53113533377 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53113533377 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53113533377 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53113533377 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 2 |  |  |  |
| 53113533377 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 53113533377 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53113533377 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53113533377 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53113533377 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53113533377 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **53116531794#1** |  |  | 25 | 0 | 5 | 3 |
| 53116531794 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53116531794 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53116531794 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53116531794 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53116531794 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53116531794 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53116531794 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53116531794 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 2 |  |  |  |
| 53116531794 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 53116531794 | Atomaton Patrol / dashboard | `api graphql` | 5 |  |  |  |
| 53116531794 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **53117238255#1** |  |  | 2 | 0 |  |  |
| 53117238255 | Atomaton New Release / notify | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 53117238255 | Atomaton New Release / notify | `issue list` | 1 |  |  |  |
| **53119655214#1** |  |  | 19 | 0 | 6 | 0 |
| 53119655214 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53119655214 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53119655214 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53119655214 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53119655214 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53119655214 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53119655214 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53119655214 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 1 |  |  |  |
| 53119655214 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 53119655214 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **53122804368#1** |  |  | 24 | 0 | 6 | -5 |
| 53122804368 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53122804368 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53122804368 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53122804368 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53122804368 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53122804368 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53122804368 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53122804368 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 1 |  |  |  |
| 53122804368 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 53122804368 | Atomaton Patrol / dashboard | `api graphql` | 5 |  |  |  |
| 53122804368 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **53123396130#1** |  |  | 2 | 0 |  |  |
| 53123396130 | Atomaton New Release / notify | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 53123396130 | Atomaton New Release / notify | `issue list` | 1 |  |  |  |
| **53125971433#1** |  |  | 21 | 0 | 5 | 0 |
| 53125971433 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53125971433 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53125971433 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53125971433 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53125971433 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| 53125971433 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53125971433 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 3 |  |  |  |
| 53125971433 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53125971433 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53125971433 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| **53129136665#1** |  |  | 23 | 0 | 3 | 1 |
| 53129136665 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53129136665 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53129136665 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53129136665 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53129136665 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53129136665 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53129136665 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53129136665 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 53129136665 | Atomaton Patrol / dashboard | `api graphql` | 5 |  |  |  |
| 53129136665 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **53129677060#1** |  |  | 2 | 0 |  |  |
| 53129677060 | Atomaton New Release / notify | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 53129677060 | Atomaton New Release / notify | `issue list` | 1 |  |  |  |
| **53132356713#1** |  |  | 20 | 0 | 7 | 0 |
| 53132356713 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53132356713 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53132356713 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53132356713 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53132356713 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53132356713 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53132356713 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53132356713 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 2 |  |  |  |
| 53132356713 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 53132356713 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **53135555467#1** |  |  | 14 | 0 | 3 | 2 |
| 53135555467 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53135555467 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53135555467 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53135555467 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 1 |  |  |  |
| 53135555467 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 53135555467 | Atomaton Patrol / dashboard | `api graphql` | 5 |  |  |  |
| 53135555467 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **53136514489#1** |  |  | 15 | 1 |  |  |
| 53136514489 | Atomaton Validate PR / validate | `release download` | 3 |  |  |  |
| 53136514489 | Atomaton Validate PR / validate | `api repos/:repo/commits/bc683388623cf2fc86ca6a6ca317f4e1838aa627/check-runs` | 2 |  |  |  |
| 53136514489 | Atomaton Validate PR / validate | `pr view` | 2 |  |  |  |
| 53136514489 | Atomaton Validate PR / validate | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 1 |  |  |  |
| 53136514489 | Atomaton Validate PR / validate | `api repos/:repo/check-runs` | 1 |  |  |  |
| 53136514489 | Atomaton Validate PR / validate | `api repos/:repo/compare/1ddb21638250a7b7b8566ea92518b78bb4447b02...bc683388623cf2fc86ca6a6ca317f4e1838aa627` | 1 |  |  |  |
| 53136514489 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n/comments` | 1 |  |  |  |
| 53136514489 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 53136514489 | Atomaton Validate PR / validate | `issue list` | 1 |  |  |  |
| 53136514489 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
| 53136514489 | Atomaton Validate PR / validate | `workflow view` | 1 |  |  |  |
| **53136751085#1** |  |  | 29 | 8 |  |  |
| 53136751085 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n/comments` | 10 |  |  |  |
| 53136751085 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n` | 3 |  |  |  |
| 53136751085 | Atomaton Validate PR / validate | `pr view` | 3 |  |  |  |
| 53136751085 | Atomaton Validate PR / validate | `release download` | 3 |  |  |  |
| 53136751085 | Atomaton Validate PR / validate | `api repos/:repo/commits/bc683388623cf2fc86ca6a6ca317f4e1838aa627/check-runs` | 2 |  |  |  |
| 53136751085 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n` | 1 |  |  |  |
| 53136751085 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n/jobs` | 1 |  |  |  |
| 53136751085 | Atomaton Validate PR / validate | `api repos/:repo/check-runs/:n` | 1 |  |  |  |
| 53136751085 | Atomaton Validate PR / validate | `api repos/:repo/commits/bc683388623cf2fc86ca6a6ca317f4e1838aa627/statuses` | 1 |  |  |  |
| 53136751085 | Atomaton Validate PR / validate | `api repos/:repo/compare/1ddb21638250a7b7b8566ea92518b78bb4447b02...bc683388623cf2fc86ca6a6ca317f4e1838aa627` | 1 |  |  |  |
| 53136751085 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 53136751085 | Atomaton Validate PR / validate | `issue list` | 1 |  |  |  |
| 53136751085 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
| **53137155218#1** |  |  | 15 | 1 |  |  |
| 53137155218 | Atomaton Validate PR / validate | `release download` | 3 |  |  |  |
| 53137155218 | Atomaton Validate PR / validate | `api repos/:repo/commits/c59c4f84c69ceb386d8b491fb5065c463a0445c4/check-runs` | 2 |  |  |  |
| 53137155218 | Atomaton Validate PR / validate | `pr view` | 2 |  |  |  |
| 53137155218 | Atomaton Validate PR / validate | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 1 |  |  |  |
| 53137155218 | Atomaton Validate PR / validate | `api repos/:repo/check-runs` | 1 |  |  |  |
| 53137155218 | Atomaton Validate PR / validate | `api repos/:repo/compare/1ddb21638250a7b7b8566ea92518b78bb4447b02...c59c4f84c69ceb386d8b491fb5065c463a0445c4` | 1 |  |  |  |
| 53137155218 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n/comments` | 1 |  |  |  |
| 53137155218 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 53137155218 | Atomaton Validate PR / validate | `issue list` | 1 |  |  |  |
| 53137155218 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
| 53137155218 | Atomaton Validate PR / validate | `workflow view` | 1 |  |  |  |
| **53137262552#1** |  |  | 46 | 13 |  |  |
| 53137262552 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n/comments` | 11 |  |  |  |
| 53137262552 | Atomaton Validate PR / validate | `run list` | 8 |  |  |  |
| 53137262552 | Atomaton Validate PR / validate | `api graphql` | 4 |  |  |  |
| 53137262552 | Atomaton Validate PR / validate | `api repos/:repo/commits/c59c4f84c69ceb386d8b491fb5065c463a0445c4/check-runs` | 3 |  |  |  |
| 53137262552 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n` | 3 |  |  |  |
| 53137262552 | Atomaton Validate PR / validate | `pr view` | 3 |  |  |  |
| 53137262552 | Atomaton Validate PR / validate | `release download` | 3 |  |  |  |
| 53137262552 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n` | 2 |  |  |  |
| 53137262552 | Atomaton Validate PR / validate | `api repos/:repo/check-runs/:n` | 2 |  |  |  |
| 53137262552 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n/jobs` | 1 |  |  |  |
| 53137262552 | Atomaton Validate PR / validate | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 1 |  |  |  |
| 53137262552 | Atomaton Validate PR / validate | `api repos/:repo/commits/c59c4f84c69ceb386d8b491fb5065c463a0445c4/statuses` | 1 |  |  |  |
| 53137262552 | Atomaton Validate PR / validate | `api repos/:repo/compare/1ddb21638250a7b7b8566ea92518b78bb4447b02...c59c4f84c69ceb386d8b491fb5065c463a0445c4` | 1 |  |  |  |
| 53137262552 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 53137262552 | Atomaton Validate PR / validate | `issue list` | 1 |  |  |  |
| 53137262552 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
| **53137364375#1** |  |  | 31 | 8 |  |  |
| 53137364375 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n/comments` | 8 |  |  |  |
| 53137364375 | Atomaton Validate PR / validate | `run list` | 4 |  |  |  |
| 53137364375 | Atomaton Validate PR / validate | `pr view` | 3 |  |  |  |
| 53137364375 | Atomaton Validate PR / validate | `release download` | 3 |  |  |  |
| 53137364375 | Atomaton Validate PR / validate | `api graphql` | 2 |  |  |  |
| 53137364375 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n` | 2 |  |  |  |
| 53137364375 | Atomaton Validate PR / validate | `api repos/:repo/commits/c59c4f84c69ceb386d8b491fb5065c463a0445c4/check-runs` | 2 |  |  |  |
| 53137364375 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n` | 2 |  |  |  |
| 53137364375 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n/jobs` | 1 |  |  |  |
| 53137364375 | Atomaton Validate PR / validate | `api repos/:repo/commits/c59c4f84c69ceb386d8b491fb5065c463a0445c4/statuses` | 1 |  |  |  |
| 53137364375 | Atomaton Validate PR / validate | `api repos/:repo/compare/1ddb21638250a7b7b8566ea92518b78bb4447b02...c59c4f84c69ceb386d8b491fb5065c463a0445c4` | 1 |  |  |  |
| 53137364375 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 53137364375 | Atomaton Validate PR / validate | `issue list` | 1 |  |  |  |
