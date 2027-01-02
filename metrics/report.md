# Agent metrics

Read from the sessions stored on this branch. Nothing here is recorded specially: every number is something the agents already wrote down while working.

Generated 2027-01-02.

A session appears in a dated window only if it recorded when its runs ended. Sessions from before run recording existed are counted under All time alone, so the dated windows are thinner than the project was — that gap closes as new sessions arrive, not by anything changing here.

## Runs

| window | runs | gave up | median seconds | longest | median round trips | median seconds each |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Last 7 days | 32 | 6.3% | 50 | 874 | 5 | 9.0 |
| Last 30 days | 52 | 3.8% | 34 | 874 | 5 | 7.5 |
| Last year | 67 | 4.5% | 48 | 3,201 | 6 | 7.7 |
| All time | 67 | 4.5% | 48 | 3,201 | 6 | 7.7 |

**Gave up** is every ending that is not `completed` — a ceiling reached, a person asking, a provider hanging up, a loop cut short. Each one is a mechanism deciding the run should not continue, which is worth watching whether or not it was right.

What is left over is not the same as work delivered. `completed` is the core saying its own loop ended rather than being stopped — it says nothing about whether the run produced a report. **Ran to an end without a report**, in each window below, is that question asked separately.

| ended because | runs |
| --- | ---: |
| `completed` | 64 |
| `stopped` | 2 |
| `failed` | 1 |

## Last 7 days

23 sessions.

**Ran to an end without a report:** 9 of 21 sessions whose last run the core recorded as `completed` — 42.9%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**11,869,835 tokens** over 11 runs that reported them, **98.8% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**68.3% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 1,025,767 | 2,189,704 | 2,704,477 | 2,704,477 | 11,869,835 |
| messages per session | 43 | 73 | 77 | 77 | 916 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 10 | 43.5% |
| `engineer` | 9 | 39.1% |
| `atomaton` | 4 | 17.4% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 132 | 0 | 0 | 0% |
| `bash` | 71 | 10 | 0 | 14.1% |
| `grep` | 36 | 1 | 0 | 2.8% |
| `get_issue_comments` | 15 | 0 | 0 | 0% |
| `fetch` | 14 | 0 | 0 | 0% |
| `load_skill` | 13 | 0 | 0 | 0% |
| `get_pr` | 10 | 0 | 0 | 0% |
| `check_merge_readiness` | 9 | 0 | 0 | 0% |
| `commit_and_push` | 9 | 0 | 0 | 0% |
| `get_issue` | 9 | 0 | 0 | 0% |
| `launch_sub_agent` | 6 | 0 | 0 | 0% |
| `search_issues` | 6 | 0 | 0 | 0% |
| `edit` | 5 | 0 | 0 | 0% |
| `create_pr` | 4 | 0 | 0 | 0% |
| `create_sub_issue` | 4 | 0 | 0 | 0% |
| `delegate` | 4 | 0 | 0 | 0% |
| `get_pr_reviews` | 4 | 0 | 0 | 0% |
| `list_prs` | 4 | 0 | 0 | 0% |
| `get_pr_diff` | 3 | 0 | 0 | 0% |
| `hand_off_after_ci` | 3 | 0 | 0 | 0% |
| `list` | 3 | 0 | 0 | 0% |
| `merge_pr` | 3 | 0 | 0 | 0% |
| `request_close_issue` | 3 | 0 | 0 | 0% |
| `get_issue_family` | 2 | 0 | 0 | 0% |
| `return_to_parent` | 2 | 0 | 0 | 0% |
| `update_pr` | 2 | 0 | 0 | 0% |
| `write` | 2 | 0 | 0 | 0% |
| `get_check_runs` | 1 | 0 | 0 | 0% |
| `list_issues` | 1 | 0 | 0 | 0% |
| `merge_base_into_branch` | 1 | 0 | 0 | 0% |
| `read_public_thread` | 1 | 0 | 0 | 0% |
| `search_public_issues` | 1 | 0 | 0 | 0% |
| `search_remote_code` | 1 | 1 | 0 | 100% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 57 | 80.3% |
| `edit` | 7 | 9.9% |
| `verify` | 5 | 7% |
| `search` | 2 | 2.8% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 13 | 100% |

## Last 30 days

40 sessions.

**Ran to an end without a report:** 12 of 38 sessions whose last run the core recorded as `completed` — 31.6%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**15,939,167 tokens** over 25 runs that reported them, **98.8% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**73% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 218,757 | 1,598,396 | 2,704,477 | 2,704,477 | 15,939,167 |
| messages per session | 24 | 67 | 77 | 77 | 1,251 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 17 | 42.5% |
| `engineer` | 13 | 32.5% |
| `atomaton` | 9 | 22.5% |
| `architect` | 1 | 2.5% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 151 | 0 | 0 | 0% |
| `bash` | 104 | 11 | 2 | 10.6% |
| `grep` | 55 | 1 | 0 | 1.8% |
| `fetch` | 17 | 0 | 0 | 0% |
| `get_issue_comments` | 17 | 0 | 0 | 0% |
| `check_merge_readiness` | 16 | 0 | 0 | 0% |
| `commit_and_push` | 15 | 0 | 0 | 0% |
| `get_pr` | 15 | 0 | 0 | 0% |
| `load_skill` | 15 | 0 | 0 | 0% |
| `get_issue` | 13 | 0 | 0 | 0% |
| `edit` | 7 | 0 | 0 | 0% |
| `create_pr` | 6 | 0 | 0 | 0% |
| `launch_sub_agent` | 6 | 0 | 0 | 0% |
| `list` | 6 | 0 | 0 | 0% |
| `request_close_issue` | 6 | 0 | 0 | 0% |
| `search_issues` | 6 | 0 | 0 | 0% |
| `get_pr_diff` | 5 | 0 | 0 | 0% |
| `get_pr_reviews` | 5 | 0 | 0 | 0% |
| `merge_pr` | 5 | 0 | 0 | 0% |
| `create_sub_issue` | 4 | 0 | 0 | 0% |
| `delegate` | 4 | 0 | 0 | 0% |
| `list_prs` | 4 | 0 | 0 | 0% |
| `get_check_runs` | 3 | 0 | 0 | 0% |
| `glob` | 3 | 0 | 0 | 0% |
| `hand_off_after_ci` | 3 | 0 | 0 | 0% |
| `get_issue_family` | 2 | 0 | 0 | 0% |
| `return_to_parent` | 2 | 0 | 0 | 0% |
| `update_pr` | 2 | 0 | 0 | 0% |
| `write` | 2 | 0 | 0 | 0% |
| `get_branch` | 1 | 0 | 0 | 0% |
| `list_issues` | 1 | 0 | 0 | 0% |
| `list_pr_review_comments` | 1 | 0 | 0 | 0% |
| `merge_base_into_branch` | 1 | 0 | 0 | 0% |
| `read_public_thread` | 1 | 0 | 0 | 0% |
| `search_public_issues` | 1 | 0 | 0 | 0% |
| `search_remote_code` | 1 | 1 | 0 | 100% |
| `sync_branch` | 1 | 1 | 0 | 100% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 86 | 82.7% |
| `edit` | 10 | 9.6% |
| `verify` | 5 | 4.8% |
| `search` | 3 | 2.9% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 15 | 100% |

## Last year

50 sessions.

**Ran to an end without a report:** 12 of 47 sessions whose last run the core recorded as `completed` — 25.5%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**23,634,545 tokens** over 34 runs that reported them, **98.5% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**78% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 384,113 | 1,490,172 | 2,704,477 | 2,704,477 | 23,634,545 |
| messages per session | 41 | 73 | 99 | 99 | 1,871 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 23 | 46% |
| `atomaton` | 13 | 26% |
| `engineer` | 13 | 26% |
| `architect` | 1 | 2% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 246 | 0 | 0 | 0% |
| `bash` | 155 | 15 | 8 | 9.7% |
| `grep` | 113 | 1 | 0 | 0.9% |
| `fetch` | 45 | 2 | 0 | 4.4% |
| `list` | 34 | 0 | 0 | 0% |
| `get_issue_comments` | 26 | 0 | 0 | 0% |
| `get_pr` | 25 | 0 | 0 | 0% |
| `check_merge_readiness` | 23 | 0 | 0 | 0% |
| `commit_and_push` | 22 | 1 | 0 | 4.5% |
| `load_skill` | 22 | 0 | 0 | 0% |
| `get_issue` | 14 | 0 | 0 | 0% |
| `edit` | 13 | 0 | 0 | 0% |
| `get_pr_reviews` | 11 | 0 | 0 | 0% |
| `create_pr` | 10 | 1 | 0 | 10% |
| `get_check_runs` | 10 | 0 | 0 | 0% |
| `get_pr_diff` | 10 | 0 | 0 | 0% |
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
| `hand_off_after_ci` | 3 | 0 | 0 | 0% |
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
| `other` | 120 | 77.4% |
| `edit` | 12 | 7.7% |
| `search` | 10 | 6.5% |
| `verify` | 9 | 5.8% |
| `open` | 4 | 2.6% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 21 | 95.5% |
| `web-search` | 1 | 4.5% |

## All time

70 sessions.

**Ran to an end without a report:** 12 of 47 sessions whose last run the core recorded as `completed` — 25.5%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

Neither figure covers 20 sessions with no run record at all — without one, neither question can be asked. Everything from before atoma recorded its runs is in there.

**23,634,545 tokens** over 34 runs that reported them, **98.5% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**78% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 384,113 | 1,490,172 | 2,704,477 | 2,704,477 | 23,634,545 |
| messages per session | 18 | 67 | 99 | 99 | 1,971 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 43 | 61.4% |
| `atomaton` | 13 | 18.6% |
| `engineer` | 13 | 18.6% |
| `architect` | 1 | 1.4% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 246 | 0 | 0 | 0% |
| `bash` | 155 | 15 | 8 | 9.7% |
| `grep` | 113 | 1 | 0 | 0.9% |
| `fetch` | 45 | 2 | 0 | 4.4% |
| `list` | 34 | 0 | 0 | 0% |
| `get_issue_comments` | 26 | 0 | 0 | 0% |
| `get_pr` | 25 | 0 | 0 | 0% |
| `check_merge_readiness` | 23 | 0 | 0 | 0% |
| `commit_and_push` | 22 | 1 | 0 | 4.5% |
| `load_skill` | 22 | 0 | 0 | 0% |
| `get_issue` | 14 | 0 | 0 | 0% |
| `edit` | 13 | 0 | 0 | 0% |
| `get_pr_reviews` | 11 | 0 | 0 | 0% |
| `create_pr` | 10 | 1 | 0 | 10% |
| `get_check_runs` | 10 | 0 | 0 | 0% |
| `get_pr_diff` | 10 | 0 | 0 | 0% |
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
| `hand_off_after_ci` | 3 | 0 | 0 | 0% |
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
| `other` | 120 | 77.4% |
| `edit` | 12 | 7.7% |
| `search` | 10 | 6.5% |
| `verify` | 9 | 5.8% |
| `open` | 4 | 2.6% |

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
| `atomaton-github-mcp/commit_and_push` | 8 | 95 | 11.9 | `api repos/:repo/issues/:n` 22, `api repos/:repo/issues/:n/comments` 22, `api graphql` 15, `pr list` 8, `api repos/:repo/pulls/:n/files` 6, `run list` 5, `workflow run` 5, `api repos/:repo/collaborators/yuma-seno/permission` 3, `api repos/:repo/git/refs` 2, `api repos/:repo/pulls` 2, `api repos/:repo/actions/runs/:n/jobs` 1, `api repos/:repo/git/matching-refs/heads/atomaton/issue-113` 1, `api repos/:repo/git/matching-refs/heads/atomaton/issue-114` 1, `api repos/:repo/git/matching-refs/heads/atomaton/issue-121` 1, `api repos/:repo/git/matching-refs/heads/atomaton/issue-122` 1 |
| `atomaton-github-mcp/check_merge_readiness` | 10 | 88 | 8.8 | `api repos/:repo/pulls/:n/files` 12, `api repos/:repo/actions/runs` 10, `api repos/:repo/actions/workflows/atomaton-check.yml/runs` 10, `api repos/:repo/issues/:n/comments` 10, `pr view` 10, `api repos/:repo/rules/branches/main` 8, `api graphql` 6, `api repos/:repo/commits/8fb4927e56057c960f9404aaaca3496f7e7a68eb/check-runs` 2, `api repos/:repo/commits/c59c4f84c69ceb386d8b491fb5065c463a0445c4/check-runs` 2, `api repos/:repo/compare/main...8fb4927e56057c960f9404aaaca3496f7e7a68eb` 2, `api repos/:repo/compare/main...c59c4f84c69ceb386d8b491fb5065c463a0445c4` 2, `api repos/:repo/commits/0a4ff17a1a313cec81656042dfa0b88ed790c061/check-runs` 1, `api repos/:repo/commits/8b2194c9711e3f7e0d926473d96e64de3e08878c/check-runs` 1, `api repos/:repo/commits/917ed6e07fd13c5abdccd93eaec7a1b3463b205e/check-runs` 1, `api repos/:repo/commits/9a4866d24357e29f9d27dac750efb9f32bdb577b/check-runs` 1, `api repos/:repo/commits/ad9c67da52c52ed926d24e7c763d5008bbdce143/check-runs` 1, `api repos/:repo/commits/f76ae53a60cb2030587b26e9162907aa2f8e0473/check-runs` 1, `api repos/:repo/compare/atomaton/issue-113...917ed6e07fd13c5abdccd93eaec7a1b3463b205e` 1, `api repos/:repo/compare/atomaton/issue-121...f76ae53a60cb2030587b26e9162907aa2f8e0473` 1, `api repos/:repo/compare/main...0a4ff17a1a313cec81656042dfa0b88ed790c061` 1, `api repos/:repo/compare/main...8b2194c9711e3f7e0d926473d96e64de3e08878c` 1, `api repos/:repo/compare/main...9a4866d24357e29f9d27dac750efb9f32bdb577b` 1, `api repos/:repo/compare/main...ad9c67da52c52ed926d24e7c763d5008bbdce143` 1, `api repos/:repo/rules/branches/atomaton/issue-113` 1, `api repos/:repo/rules/branches/atomaton/issue-121` 1 |
| `atomaton-github-mcp/create_sub_issue` | 4 | 52 | 13.0 | `api graphql` 16, `api repos/:repo/issues/:n` 8, `api repos/:repo/issues/:n/comments` 8, `api repos/:repo/collaborators` 4, `api repos/:repo/collaborators/yuma-seno/permission` 4, `issue create` 4, `issue list` 4, `label create` 4 |
| `atomaton-github-mcp/get_issue_comments` | 14 | 47 | 3.4 | `api graphql` 33, `issue view` 14 |
| `atomaton-search-mcp/search_issues` | 6 | 44 | 7.3 | `api repos/:repo/issues/:n/comments` 23, `api repos/:repo/issues` 11, `api repos/:repo/issues/:n` 4, `api rate_limit` 3, `api repos/:repo/issues/comments` 3 |
| `atomaton-github-mcp/get_issue` | 8 | 29 | 3.6 | `api graphql` 21, `issue view` 8 |
| `atomaton-github-mcp/update_pr` | 2 | 16 | 8.0 | `api repos/:repo/issues/:n` 6, `api repos/:repo/issues/:n/comments` 4, `api repos/:repo/collaborators` 2, `pr edit` 2, `pr view` 2 |
| `atomaton-github-mcp/get_pr` | 14 | 14 | 1.0 | `pr view` 14 |
| `atomaton-github-mcp/hand_off_after_ci` | 2 | 10 | 5.0 | `api repos/:repo/issues/:n` 4, `api repos/:repo/issues/:n/comments` 2, `issue comment` 2, `pr view` 2 |
| `atomaton-github-mcp/get_pr_reviews` | 9 | 9 | 1.0 | `pr view` 9 |
| `atomaton-github-mcp/get_pr_diff` | 7 | 8 | 1.1 | `api repos/:repo/pulls/:n` 7, `api repos/:repo/pulls/:n/files` 1 |
| `atomaton-github-mcp/list_prs` | 4 | 8 | 2.0 | `api graphql` 4, `pr list` 4 |
| `atomaton-github-mcp/search_remote_code` | 1 | 7 | 7.0 | `api rate_limit` 4, `search code` 3 |
| `atomaton-github-mcp/merge_base_into_branch` | 1 | 6 | 6.0 | `api graphql` 3, `api repos/:repo/collaborators/yuma-seno/permission` 1, `api repos/:repo/issues/:n` 1, `api repos/:repo/issues/:n/comments` 1 |
| `atomaton-github-mcp/list_workflow_runs` | 3 | 3 | 1.0 | `api repos/:repo/actions/runs` 1, `api repos/:repo/actions/workflows/atomaton-check.yml/runs` 1, `api repos/:repo/actions/workflows/atomaton-validate-pr.yml/runs` 1 |
| `atomaton-github-public-mcp/read_public_thread` | 1 | 3 | 3.0 | `api repos/:repo/issues/:n` 1, `api repos/:repo/issues/:n/comments` 1, `api repos/:repo/pulls/:n/reviews` 1 |
| `atomaton-github-mcp/get_check_runs` | 2 | 2 | 1.0 | `api repos/:repo/commits/3264fbd634fdc0e3413e30cc6986e1ecd516afba/check-runs` 1, `api repos/:repo/commits/9a4866d24357e29f9d27dac750efb9f32bdb577b/check-runs` 1 |
| `atomaton-github-mcp/get_job_log` | 2 | 2 | 1.0 | `api repos/:repo/actions/jobs/:n/logs` 2 |
| `atomaton-github-mcp/get_workflow_run` | 1 | 2 | 2.0 | `api repos/:repo/actions/runs/:n` 1, `api repos/:repo/actions/runs/:n/jobs` 1 |
| `atomaton-github-public-mcp/search_public_issues` | 1 | 2 | 2.0 | `api rate_limit` 1, `api search/issues` 1 |
| `atomaton-github-mcp/get_branch` | 1 | 1 | 1.0 | `api repos/:repo/branches/atomaton/update-v0.46.5` 1 |
| `atomaton-github-mcp/list_issues` | 1 | 1 | 1.0 | `issue list` 1 |
| `atomaton-github-mcp/list_pr_review_comments` | 1 | 1 | 1.0 | `api repos/:repo/pulls/:n/comments` 1 |
| `atomaton-files-mcp/read` | 643 | 0 | 0.0 |  |
| `atomaton-shell-mcp/bash@untrusted` | 90 | 0 | 0.0 |  |
| `atomaton-files-mcp/grep` | 69 | 0 | 0.0 |  |
| `atomaton-files-mcp/read@untrusted` | 53 | 0 | 0.0 |  |
| `atomaton-web-mcp/fetch` | 19 | 0 | 0.0 |  |
| `atomaton-files-mcp/grep@untrusted` | 9 | 0 | 0.0 |  |
| `atomaton-files-mcp/list@untrusted` | 7 | 0 | 0.0 |  |
| `atomaton-files-mcp/edit@untrusted` | 5 | 0 | 0.0 |  |
| `atomaton-files-mcp/list` | 5 | 0 | 0.0 |  |
| `atomaton-delegate-mcp/delegate` | 4 | 0 | 0.0 |  |
| `atomaton-files-mcp/glob` | 2 | 0 | 0.0 |  |
| `atomaton-files-mcp/write` | 2 | 0 | 0.0 |  |
| `atomaton-github-mcp/get_issue_family` | 2 | 0 | 0.0 |  |
| `atomaton-delegate-mcp/delegate_large` | 1 | 0 | 0.0 |  |
| `atomaton-files-mcp/edit` | 1 | 0 | 0.0 |  |
| `atomaton-files-mcp/glob@untrusted` | 1 | 0 | 0.0 |  |
| `atomaton-files-mcp/write@untrusted` | 1 | 0 | 0.0 |  |

### Last hour, all runs

| workflow | endpoint | calls |
| --- | --- | --- |
| **Atomaton Validate PR** | (all) | 107 |
| Atomaton Validate PR | `api repos/:repo/issues/:n/comments` | 25 |
| Atomaton Validate PR | `release download` | 12 |
| Atomaton Validate PR | `pr view` | 10 |
| Atomaton Validate PR | `run list` | 8 |
| Atomaton Validate PR | `api repos/:repo/issues/:n` | 6 |
| Atomaton Validate PR | `api repos/:repo/commits/77eeaa88808b4075e5157ac14ba6d3116ff3fc02/check-runs` | 5 |
| Atomaton Validate PR | `api graphql` | 4 |
| Atomaton Validate PR | `api repos/:repo/commits/752c6cf78ead0bbb6c02919049274c47eec13a7a/check-runs` | 4 |
| Atomaton Validate PR | `api repos/:repo/rules/branches/main` | 4 |
| Atomaton Validate PR | `issue list` | 4 |
| Atomaton Validate PR | `workflow run` | 4 |
| Atomaton Validate PR | `api repos/:repo/actions/runs/:n` | 3 |
| Atomaton Validate PR | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 3 |
| Atomaton Validate PR | `api repos/:repo/check-runs/:n` | 3 |
| Atomaton Validate PR | `api repos/:repo/actions/runs/:n/jobs` | 2 |
| Atomaton Validate PR | `api repos/:repo/check-runs` | 2 |
| Atomaton Validate PR | `api repos/:repo/compare/c1d47fa0bae0d4106ac0a3901a00baba7db8899f...752c6cf78ead0bbb6c02919049274c47eec13a7a` | 2 |
| Atomaton Validate PR | `api repos/:repo/compare/c1d47fa0bae0d4106ac0a3901a00baba7db8899f...77eeaa88808b4075e5157ac14ba6d3116ff3fc02` | 2 |
| Atomaton Validate PR | `workflow view` | 2 |
| Atomaton Validate PR | `api repos/:repo/commits/752c6cf78ead0bbb6c02919049274c47eec13a7a/statuses` | 1 |
| Atomaton Validate PR | `api repos/:repo/commits/77eeaa88808b4075e5157ac14ba6d3116ff3fc02/statuses` | 1 |
| **Atomaton Patrol** | (all) | 44 |
| Atomaton Patrol | `api rate_limit` | 14 |
| Atomaton Patrol | `api repos/:repo/issues` | 8 |
| Atomaton Patrol | `api graphql` | 5 |
| Atomaton Patrol | `api repos/:repo/actions/artifacts` | 4 |
| Atomaton Patrol | `issue list` | 4 |
| Atomaton Patrol | `api repos/:repo/actions/artifacts/:n/zip` | 3 |
| Atomaton Patrol | `api repos/:repo/actions/runs` | 2 |
| Atomaton Patrol | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 2 |
| Atomaton Patrol | `api repos/:repo/issues/comments` | 2 |

Total: 151 calls.

### By hour

| hour (UTC) | runs | calls | 304 | by workflow |
| --- | --- | --- | --- | --- |
| 2027-01-02 04:00 | 3 | 52 | 0 | Atomaton Patrol: 50, Atomaton New Release: 2 |
| 2027-01-02 05:00 | 3 | 47 | 0 | Atomaton Patrol: 45, Atomaton New Release: 2 |
| 2027-01-02 06:00 | 3 | 46 | 0 | Atomaton Patrol: 44, Atomaton New Release: 2 |
| 2027-01-02 07:00 | 3 | 45 | 0 | Atomaton Patrol: 43, Atomaton New Release: 2 |
| 2027-01-02 08:00 | 3 | 47 | 0 | Atomaton Patrol: 45, Atomaton New Release: 2 |
| 2027-01-02 09:00 | 5 | 131 | 23 | Atomaton Patrol: 24, Atomaton Validate PR: 107 |

### Quotas by hour

Lowest `remaining` / `limit` GitHub returned in the hour. Jobs read it now and then, not after every call, so the real low can be lower. `unknown`: not read in that hour. A quota is shared by everything that uses its token, so figures of two repositories are not to be added.

| hour (UTC) | github.token core | github.token graphql | github.token search | github.token code_search | ATOMATON_UPDATE_TOKEN core | ATOMATON_UPDATE_TOKEN graphql |
| --- | --- | --- | --- | --- | --- | --- |
| 2027-01-02 04:00 | 4956 / 5000 | 4956 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2027-01-02 05:00 | 4991 / 5000 | 4997 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2027-01-02 06:00 | 4989 / 5000 | 4997 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2027-01-02 07:00 | 4992 / 5000 | 4997 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2027-01-02 08:00 | 4991 / 5000 | 4994 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2027-01-02 09:00 | 4993 / 5000 | 4993 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |

### By run (latest 20)

| run | workflow / job | endpoint | calls | 304 | core.used Δ | graphql.used Δ |
| --- | --- | --- | --- | --- | --- | --- |
| **53245421190#1** |  |  | 30 | 0 | 18 | 6 |
| 53245421190 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53245421190 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53245421190 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53245421190 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53245421190 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 7 |  |  |  |
| 53245421190 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53245421190 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53245421190 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 53245421190 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53245421190 | Atomaton Patrol / dashboard | `api graphql` | 5 |  |  |  |
| 53245421190 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **53246128350#1** |  |  | 2 | 0 |  |  |
| 53246128350 | Atomaton New Release / notify | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 53246128350 | Atomaton New Release / notify | `issue list` | 1 |  |  |  |
| **53248495400#1** |  |  | 20 | 0 | 8 | 2 |
| 53248495400 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53248495400 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53248495400 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53248495400 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53248495400 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53248495400 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53248495400 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 2 |  |  |  |
| 53248495400 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 53248495400 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53248495400 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **53251497084#1** |  |  | 25 | 0 | 8 | 4 |
| 53251497084 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53251497084 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53251497084 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53251497084 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53251497084 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53251497084 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53251497084 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53251497084 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 2 |  |  |  |
| 53251497084 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 53251497084 | Atomaton Patrol / dashboard | `api graphql` | 5 |  |  |  |
| 53251497084 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **53252039818#1** |  |  | 2 | 0 |  |  |
| 53252039818 | Atomaton New Release / notify | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 53252039818 | Atomaton New Release / notify | `issue list` | 1 |  |  |  |
| **53254527868#1** |  |  | 20 | 0 | 4 | 2 |
| 53254527868 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53254527868 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53254527868 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53254527868 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53254527868 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53254527868 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53254527868 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53254527868 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 2 |  |  |  |
| 53254527868 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 53254527868 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **53257473682#1** |  |  | 23 | 0 | -9 | 2 |
| 53257473682 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53257473682 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53257473682 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53257473682 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53257473682 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53257473682 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53257473682 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53257473682 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 53257473682 | Atomaton Patrol / dashboard | `api graphql` | 5 |  |  |  |
| 53257473682 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **53258404087#1** |  |  | 2 | 0 |  |  |
| 53258404087 | Atomaton New Release / notify | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 53258404087 | Atomaton New Release / notify | `issue list` | 1 |  |  |  |
| **53261070489#1** |  |  | 21 | 0 | 5 | 1 |
| 53261070489 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53261070489 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53261070489 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53261070489 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53261070489 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53261070489 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 3 |  |  |  |
| 53261070489 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53261070489 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53261070489 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 53261070489 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **53263516036#1** |  |  | 23 | 0 | 4 | 0 |
| 53263516036 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53263516036 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53263516036 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53263516036 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 53263516036 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53263516036 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53263516036 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53263516036 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53263516036 | Atomaton Patrol / dashboard | `api graphql` | 5 |  |  |  |
| 53263516036 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **53264084333#1** |  |  | 2 | 0 |  |  |
| 53264084333 | Atomaton New Release / notify | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 53264084333 | Atomaton New Release / notify | `issue list` | 1 |  |  |  |
| **53266559272#1** |  |  | 20 | 0 | 8 | 2 |
| 53266559272 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53266559272 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53266559272 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53266559272 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53266559272 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53266559272 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53266559272 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53266559272 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 2 |  |  |  |
| 53266559272 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 53266559272 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **53269543533#1** |  |  | 25 | 0 | 4 | 4 |
| 53269543533 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53269543533 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53269543533 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53269543533 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53269543533 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53269543533 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53269543533 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53269543533 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 2 |  |  |  |
| 53269543533 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 53269543533 | Atomaton Patrol / dashboard | `api graphql` | 5 |  |  |  |
| 53269543533 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **53270241115#1** |  |  | 2 | 0 |  |  |
| 53270241115 | Atomaton New Release / notify | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 53270241115 | Atomaton New Release / notify | `issue list` | 1 |  |  |  |
| **53272614703#1** |  |  | 20 | 0 | -5 | 1 |
| 53272614703 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53272614703 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53272614703 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53272614703 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53272614703 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53272614703 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| 53272614703 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53272614703 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53272614703 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 2 |  |  |  |
| 53272614703 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| **53275607321#1** |  |  | 24 | 0 | 3 | -6 |
| 53275607321 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53275607321 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53275607321 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53275607321 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53275607321 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53275607321 | Atomaton Patrol / dashboard | `api graphql` | 5 |  |  |  |
| 53275607321 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| 53275607321 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53275607321 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53275607321 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 1 |  |  |  |
| 53275607321 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| **53276252523#1** |  |  | 15 | 1 |  |  |
| 53276252523 | Atomaton Validate PR / validate | `release download` | 3 |  |  |  |
| 53276252523 | Atomaton Validate PR / validate | `api repos/:repo/commits/752c6cf78ead0bbb6c02919049274c47eec13a7a/check-runs` | 2 |  |  |  |
| 53276252523 | Atomaton Validate PR / validate | `pr view` | 2 |  |  |  |
| 53276252523 | Atomaton Validate PR / validate | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 1 |  |  |  |
| 53276252523 | Atomaton Validate PR / validate | `api repos/:repo/check-runs` | 1 |  |  |  |
| 53276252523 | Atomaton Validate PR / validate | `api repos/:repo/compare/c1d47fa0bae0d4106ac0a3901a00baba7db8899f...752c6cf78ead0bbb6c02919049274c47eec13a7a` | 1 |  |  |  |
| 53276252523 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n/comments` | 1 |  |  |  |
| 53276252523 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 53276252523 | Atomaton Validate PR / validate | `issue list` | 1 |  |  |  |
| 53276252523 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
| 53276252523 | Atomaton Validate PR / validate | `workflow view` | 1 |  |  |  |
| **53276465114#1** |  |  | 30 | 8 |  |  |
| 53276465114 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n/comments` | 11 |  |  |  |
| 53276465114 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n` | 3 |  |  |  |
| 53276465114 | Atomaton Validate PR / validate | `pr view` | 3 |  |  |  |
| 53276465114 | Atomaton Validate PR / validate | `release download` | 3 |  |  |  |
| 53276465114 | Atomaton Validate PR / validate | `api repos/:repo/commits/752c6cf78ead0bbb6c02919049274c47eec13a7a/check-runs` | 2 |  |  |  |
| 53276465114 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n` | 1 |  |  |  |
| 53276465114 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n/jobs` | 1 |  |  |  |
| 53276465114 | Atomaton Validate PR / validate | `api repos/:repo/check-runs/:n` | 1 |  |  |  |
| 53276465114 | Atomaton Validate PR / validate | `api repos/:repo/commits/752c6cf78ead0bbb6c02919049274c47eec13a7a/statuses` | 1 |  |  |  |
| 53276465114 | Atomaton Validate PR / validate | `api repos/:repo/compare/c1d47fa0bae0d4106ac0a3901a00baba7db8899f...752c6cf78ead0bbb6c02919049274c47eec13a7a` | 1 |  |  |  |
| 53276465114 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 53276465114 | Atomaton Validate PR / validate | `issue list` | 1 |  |  |  |
| 53276465114 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
| **53276805680#1** |  |  | 15 | 1 |  |  |
| 53276805680 | Atomaton Validate PR / validate | `release download` | 3 |  |  |  |
| 53276805680 | Atomaton Validate PR / validate | `api repos/:repo/commits/77eeaa88808b4075e5157ac14ba6d3116ff3fc02/check-runs` | 2 |  |  |  |
| 53276805680 | Atomaton Validate PR / validate | `pr view` | 2 |  |  |  |
| 53276805680 | Atomaton Validate PR / validate | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 1 |  |  |  |
| 53276805680 | Atomaton Validate PR / validate | `api repos/:repo/check-runs` | 1 |  |  |  |
| 53276805680 | Atomaton Validate PR / validate | `api repos/:repo/compare/c1d47fa0bae0d4106ac0a3901a00baba7db8899f...77eeaa88808b4075e5157ac14ba6d3116ff3fc02` | 1 |  |  |  |
| 53276805680 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n/comments` | 1 |  |  |  |
| 53276805680 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 53276805680 | Atomaton Validate PR / validate | `issue list` | 1 |  |  |  |
| 53276805680 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
| 53276805680 | Atomaton Validate PR / validate | `workflow view` | 1 |  |  |  |
| **53276896778#1** |  |  | 47 | 13 |  |  |
| 53276896778 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n/comments` | 12 |  |  |  |
| 53276896778 | Atomaton Validate PR / validate | `run list` | 8 |  |  |  |
| 53276896778 | Atomaton Validate PR / validate | `api graphql` | 4 |  |  |  |
| 53276896778 | Atomaton Validate PR / validate | `api repos/:repo/commits/77eeaa88808b4075e5157ac14ba6d3116ff3fc02/check-runs` | 3 |  |  |  |
| 53276896778 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n` | 3 |  |  |  |
| 53276896778 | Atomaton Validate PR / validate | `pr view` | 3 |  |  |  |
| 53276896778 | Atomaton Validate PR / validate | `release download` | 3 |  |  |  |
| 53276896778 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n` | 2 |  |  |  |
| 53276896778 | Atomaton Validate PR / validate | `api repos/:repo/check-runs/:n` | 2 |  |  |  |
| 53276896778 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n/jobs` | 1 |  |  |  |
| 53276896778 | Atomaton Validate PR / validate | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 1 |  |  |  |
| 53276896778 | Atomaton Validate PR / validate | `api repos/:repo/commits/77eeaa88808b4075e5157ac14ba6d3116ff3fc02/statuses` | 1 |  |  |  |
| 53276896778 | Atomaton Validate PR / validate | `api repos/:repo/compare/c1d47fa0bae0d4106ac0a3901a00baba7db8899f...77eeaa88808b4075e5157ac14ba6d3116ff3fc02` | 1 |  |  |  |
| 53276896778 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 53276896778 | Atomaton Validate PR / validate | `issue list` | 1 |  |  |  |
| 53276896778 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
