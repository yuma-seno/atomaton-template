# Agent metrics

Read from the sessions stored on this branch. Nothing here is recorded specially: every number is something the agents already wrote down while working.

Generated 2027-01-02.

A session appears in a dated window only if it recorded when its runs ended. Sessions from before run recording existed are counted under All time alone, so the dated windows are thinner than the project was — that gap closes as new sessions arrive, not by anything changing here.

## Runs

| window | runs | gave up | median seconds | longest | median round trips | median seconds each |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Last 7 days | 30 | 6.7% | 49 | 874 | 5 | 9.0 |
| Last 30 days | 50 | 4% | 31 | 874 | 5 | 7.5 |
| Last year | 65 | 4.6% | 45 | 3,201 | 5 | 7.7 |
| All time | 65 | 4.6% | 45 | 3,201 | 5 | 7.7 |

**Gave up** is every ending that is not `completed` — a ceiling reached, a person asking, a provider hanging up, a loop cut short. Each one is a mechanism deciding the run should not continue, which is worth watching whether or not it was right.

What is left over is not the same as work delivered. `completed` is the core saying its own loop ended rather than being stopped — it says nothing about whether the run produced a report. **Ran to an end without a report**, in each window below, is that question asked separately.

| ended because | runs |
| --- | ---: |
| `completed` | 62 |
| `stopped` | 2 |
| `failed` | 1 |

## Last 7 days

21 sessions.

**Ran to an end without a report:** 8 of 19 sessions whose last run the core recorded as `completed` — 42.1%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**11,869,835 tokens** over 11 runs that reported them, **98.8% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**68.3% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 1,025,767 | 2,189,704 | 2,704,477 | 2,704,477 | 11,869,835 |
| messages per session | 42 | 73 | 77 | 77 | 796 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 9 | 42.9% |
| `engineer` | 8 | 38.1% |
| `atomaton` | 4 | 19% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 108 | 0 | 0 | 0% |
| `bash` | 63 | 8 | 0 | 12.7% |
| `grep` | 30 | 1 | 0 | 3.3% |
| `load_skill` | 13 | 0 | 0 | 0% |
| `fetch` | 12 | 0 | 0 | 0% |
| `get_issue_comments` | 11 | 0 | 0 | 0% |
| `check_merge_readiness` | 8 | 0 | 0 | 0% |
| `commit_and_push` | 8 | 0 | 0 | 0% |
| `get_pr` | 8 | 0 | 0 | 0% |
| `get_issue` | 7 | 0 | 0 | 0% |
| `launch_sub_agent` | 6 | 0 | 0 | 0% |
| `search_issues` | 6 | 0 | 0 | 0% |
| `create_pr` | 4 | 0 | 0 | 0% |
| `create_sub_issue` | 4 | 0 | 0 | 0% |
| `delegate` | 4 | 0 | 0 | 0% |
| `get_pr_reviews` | 4 | 0 | 0 | 0% |
| `list_prs` | 4 | 0 | 0 | 0% |
| `list` | 3 | 0 | 0 | 0% |
| `merge_pr` | 3 | 0 | 0 | 0% |
| `request_close_issue` | 3 | 0 | 0 | 0% |
| `get_issue_family` | 2 | 0 | 0 | 0% |
| `get_pr_diff` | 2 | 0 | 0 | 0% |
| `hand_off_after_ci` | 2 | 0 | 0 | 0% |
| `return_to_parent` | 2 | 0 | 0 | 0% |
| `update_pr` | 2 | 0 | 0 | 0% |
| `write` | 2 | 0 | 0 | 0% |
| `edit` | 1 | 0 | 0 | 0% |
| `get_check_runs` | 1 | 0 | 0 | 0% |
| `list_issues` | 1 | 0 | 0 | 0% |
| `merge_base_into_branch` | 1 | 0 | 0 | 0% |
| `read_public_thread` | 1 | 0 | 0 | 0% |
| `search_public_issues` | 1 | 0 | 0 | 0% |
| `search_remote_code` | 1 | 1 | 0 | 100% |

What the agents do when they reach for a shell. `search` without a matching `open` is the shape that produced this project's most expensive runs; `edit` against `verify` is the shape that turned out not to occur at all.

| act | calls | share |
| --- | ---: | ---: |
| `other` | 53 | 84.1% |
| `edit` | 7 | 11.1% |
| `verify` | 3 | 4.8% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 13 | 100% |

## Last 30 days

38 sessions.

**Ran to an end without a report:** 11 of 36 sessions whose last run the core recorded as `completed` — 30.6%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**15,939,167 tokens** over 25 runs that reported them, **98.8% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**73% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 218,757 | 1,598,396 | 2,704,477 | 2,704,477 | 15,939,167 |
| messages per session | 23 | 66 | 77 | 77 | 1,131 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 16 | 42.1% |
| `engineer` | 12 | 31.6% |
| `atomaton` | 9 | 23.7% |
| `architect` | 1 | 2.6% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 127 | 0 | 0 | 0% |
| `bash` | 96 | 9 | 2 | 9.4% |
| `grep` | 49 | 1 | 0 | 2% |
| `check_merge_readiness` | 15 | 0 | 0 | 0% |
| `fetch` | 15 | 0 | 0 | 0% |
| `load_skill` | 15 | 0 | 0 | 0% |
| `commit_and_push` | 14 | 0 | 0 | 0% |
| `get_issue_comments` | 13 | 0 | 0 | 0% |
| `get_pr` | 13 | 0 | 0 | 0% |
| `get_issue` | 11 | 0 | 0 | 0% |
| `create_pr` | 6 | 0 | 0 | 0% |
| `launch_sub_agent` | 6 | 0 | 0 | 0% |
| `list` | 6 | 0 | 0 | 0% |
| `request_close_issue` | 6 | 0 | 0 | 0% |
| `search_issues` | 6 | 0 | 0 | 0% |
| `get_pr_reviews` | 5 | 0 | 0 | 0% |
| `merge_pr` | 5 | 0 | 0 | 0% |
| `create_sub_issue` | 4 | 0 | 0 | 0% |
| `delegate` | 4 | 0 | 0 | 0% |
| `get_pr_diff` | 4 | 0 | 0 | 0% |
| `list_prs` | 4 | 0 | 0 | 0% |
| `edit` | 3 | 0 | 0 | 0% |
| `get_check_runs` | 3 | 0 | 0 | 0% |
| `glob` | 3 | 0 | 0 | 0% |
| `get_issue_family` | 2 | 0 | 0 | 0% |
| `hand_off_after_ci` | 2 | 0 | 0 | 0% |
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
| `other` | 82 | 85.4% |
| `edit` | 10 | 10.4% |
| `verify` | 3 | 3.1% |
| `search` | 1 | 1% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 15 | 100% |

## Last year

48 sessions.

**Ran to an end without a report:** 11 of 45 sessions whose last run the core recorded as `completed` — 24.4%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

**23,634,545 tokens** over 34 runs that reported them, **98.5% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**78% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 384,113 | 1,490,172 | 2,704,477 | 2,704,477 | 23,634,545 |
| messages per session | 32 | 73 | 99 | 99 | 1,751 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 22 | 45.8% |
| `atomaton` | 13 | 27.1% |
| `engineer` | 12 | 25% |
| `architect` | 1 | 2.1% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 222 | 0 | 0 | 0% |
| `bash` | 147 | 13 | 8 | 8.8% |
| `grep` | 107 | 1 | 0 | 0.9% |
| `fetch` | 43 | 2 | 0 | 4.7% |
| `list` | 34 | 0 | 0 | 0% |
| `get_pr` | 23 | 0 | 0 | 0% |
| `check_merge_readiness` | 22 | 0 | 0 | 0% |
| `get_issue_comments` | 22 | 0 | 0 | 0% |
| `load_skill` | 22 | 0 | 0 | 0% |
| `commit_and_push` | 21 | 1 | 0 | 4.8% |
| `get_issue` | 12 | 0 | 0 | 0% |
| `get_pr_reviews` | 11 | 0 | 0 | 0% |
| `create_pr` | 10 | 1 | 0 | 10% |
| `get_check_runs` | 10 | 0 | 0 | 0% |
| `edit` | 9 | 0 | 0 | 0% |
| `get_pr_diff` | 9 | 0 | 0 | 0% |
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
| `hand_off_after_ci` | 2 | 0 | 0 | 0% |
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
| `other` | 116 | 78.9% |
| `edit` | 12 | 8.2% |
| `search` | 8 | 5.4% |
| `verify` | 7 | 4.8% |
| `open` | 4 | 2.7% |

| skill | loads | share |
| --- | ---: | ---: |
| `japanese` | 21 | 95.5% |
| `web-search` | 1 | 4.5% |

## All time

67 sessions.

**Ran to an end without a report:** 11 of 45 sessions whose last run the core recorded as `completed` — 24.4%. These are not runs that gave up: nothing stopped them, they simply ended without writing a closing line, so the work is in a saved session and nowhere a person or the next agent reads.

Neither figure covers 19 sessions with no run record at all — without one, neither question can be asked. Everything from before atoma recorded its runs is in there.

**23,634,545 tokens** over 34 runs that reported them, **98.5% of it prompt** — what the agents were made to read, not what they wrote. Anything spent on making runs cheaper belongs on that side. No money here, deliberately: of the four providers only one reports a cost, and a price table goes quietly stale and then prints confident wrong numbers.

**78% of that prompt was served from cache**, over the runs whose provider reported it. A cached prompt token costs a fraction of a fresh one, so this is most of what separates the counts above from the bill — and it is the figure that moves when what gets resent changes.

| | p50 | p90 | p99 | max | total |
| --- | ---: | ---: | ---: | ---: | ---: |
| tokens per run | 384,113 | 1,490,172 | 2,704,477 | 2,704,477 | 23,634,545 |
| messages per session | 17 | 66 | 99 | 99 | 1,846 |

| agent | sessions | share |
| --- | ---: | ---: |
| `reviewer` | 41 | 61.2% |
| `atomaton` | 13 | 19.4% |
| `engineer` | 12 | 17.9% |
| `architect` | 1 | 1.5% |

**Refused** is the machinery saying no — a denylist, an allowlist, a hook. A guard working is not a tool breaking, and a reader cannot act on the two the same way, so they are counted apart. **Failed** is everything else that came back as an error, by string match, so it is an estimate.

| tool | calls | failed | refused | failure rate |
| --- | ---: | ---: | ---: | ---: |
| `read` | 222 | 0 | 0 | 0% |
| `bash` | 147 | 13 | 8 | 8.8% |
| `grep` | 107 | 1 | 0 | 0.9% |
| `fetch` | 43 | 2 | 0 | 4.7% |
| `list` | 34 | 0 | 0 | 0% |
| `get_pr` | 23 | 0 | 0 | 0% |
| `check_merge_readiness` | 22 | 0 | 0 | 0% |
| `get_issue_comments` | 22 | 0 | 0 | 0% |
| `load_skill` | 22 | 0 | 0 | 0% |
| `commit_and_push` | 21 | 1 | 0 | 4.8% |
| `get_issue` | 12 | 0 | 0 | 0% |
| `get_pr_reviews` | 11 | 0 | 0 | 0% |
| `create_pr` | 10 | 1 | 0 | 10% |
| `get_check_runs` | 10 | 0 | 0 | 0% |
| `edit` | 9 | 0 | 0 | 0% |
| `get_pr_diff` | 9 | 0 | 0 | 0% |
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
| `hand_off_after_ci` | 2 | 0 | 0 | 0% |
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
| `other` | 116 | 78.9% |
| `edit` | 12 | 8.2% |
| `search` | 8 | 5.4% |
| `verify` | 7 | 4.8% |
| `open` | 4 | 2.7% |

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
| `atomaton-search-mcp/search_issues` | 6 | 44 | 7.3 | `api repos/:repo/issues/:n/comments` 23, `api repos/:repo/issues` 11, `api repos/:repo/issues/:n` 4, `api rate_limit` 3, `api repos/:repo/issues/comments` 3 |
| `atomaton-github-mcp/get_issue_comments` | 11 | 38 | 3.5 | `api graphql` 27, `issue view` 11 |
| `atomaton-github-mcp/get_issue` | 7 | 26 | 3.7 | `api graphql` 19, `issue view` 7 |
| `atomaton-github-mcp/update_pr` | 2 | 16 | 8.0 | `api repos/:repo/issues/:n` 6, `api repos/:repo/issues/:n/comments` 4, `api repos/:repo/collaborators` 2, `pr edit` 2, `pr view` 2 |
| `atomaton-github-mcp/get_pr` | 12 | 12 | 1.0 | `pr view` 12 |
| `atomaton-github-mcp/hand_off_after_ci` | 2 | 10 | 5.0 | `api repos/:repo/issues/:n` 4, `api repos/:repo/issues/:n/comments` 2, `issue comment` 2, `pr view` 2 |
| `atomaton-github-mcp/get_pr_reviews` | 8 | 8 | 1.0 | `pr view` 8 |
| `atomaton-github-mcp/list_prs` | 4 | 8 | 2.0 | `api graphql` 4, `pr list` 4 |
| `atomaton-github-mcp/search_remote_code` | 1 | 7 | 7.0 | `api rate_limit` 4, `search code` 3 |
| `atomaton-github-mcp/get_pr_diff` | 6 | 6 | 1.0 | `api repos/:repo/pulls/:n` 6 |
| `atomaton-github-mcp/merge_base_into_branch` | 1 | 6 | 6.0 | `api graphql` 3, `api repos/:repo/collaborators/yuma-seno/permission` 1, `api repos/:repo/issues/:n` 1, `api repos/:repo/issues/:n/comments` 1 |
| `atomaton-github-public-mcp/read_public_thread` | 1 | 3 | 3.0 | `api repos/:repo/issues/:n` 1, `api repos/:repo/issues/:n/comments` 1, `api repos/:repo/pulls/:n/reviews` 1 |
| `atomaton-github-public-mcp/search_public_issues` | 1 | 2 | 2.0 | `api rate_limit` 1, `api search/issues` 1 |
| `atomaton-github-mcp/get_check_runs` | 1 | 1 | 1.0 | `api repos/:repo/commits/9a4866d24357e29f9d27dac750efb9f32bdb577b/check-runs` 1 |
| `atomaton-github-mcp/list_issues` | 1 | 1 | 1.0 | `issue list` 1 |
| `atomaton-github-mcp/list_workflow_runs` | 1 | 1 | 1.0 | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` 1 |
| `atomaton-files-mcp/read` | 453 | 0 | 0.0 |  |
| `atomaton-shell-mcp/bash@untrusted` | 90 | 0 | 0.0 |  |
| `atomaton-files-mcp/read@untrusted` | 53 | 0 | 0.0 |  |
| `atomaton-files-mcp/grep` | 52 | 0 | 0.0 |  |
| `atomaton-web-mcp/fetch` | 15 | 0 | 0.0 |  |
| `atomaton-files-mcp/grep@untrusted` | 9 | 0 | 0.0 |  |
| `atomaton-files-mcp/list@untrusted` | 7 | 0 | 0.0 |  |
| `atomaton-files-mcp/edit@untrusted` | 5 | 0 | 0.0 |  |
| `atomaton-delegate-mcp/delegate` | 4 | 0 | 0.0 |  |
| `atomaton-files-mcp/list` | 3 | 0 | 0.0 |  |
| `atomaton-files-mcp/write` | 2 | 0 | 0.0 |  |
| `atomaton-github-mcp/get_issue_family` | 2 | 0 | 0.0 |  |
| `atomaton-delegate-mcp/delegate_large` | 1 | 0 | 0.0 |  |
| `atomaton-files-mcp/edit` | 1 | 0 | 0.0 |  |
| `atomaton-files-mcp/glob` | 1 | 0 | 0.0 |  |
| `atomaton-files-mcp/glob@untrusted` | 1 | 0 | 0.0 |  |
| `atomaton-files-mcp/write@untrusted` | 1 | 0 | 0.0 |  |

### Last hour, all runs

| workflow | endpoint | calls |
| --- | --- | --- |
| **Atomaton Validate PR** | (all) | 122 |
| Atomaton Validate PR | `api repos/:repo/issues/:n/comments` | 23 |
| Atomaton Validate PR | `release download` | 21 |
| Atomaton Validate PR | `pr view` | 15 |
| Atomaton Validate PR | `run list` | 8 |
| Atomaton Validate PR | `api repos/:repo/issues/:n` | 6 |
| Atomaton Validate PR | `api repos/:repo/compare/87213a4e326d86b8ae61be770255ea34f90ce4fc...3264fbd634fdc0e3413e30cc6986e1ecd516afba` | 5 |
| Atomaton Validate PR | `api graphql` | 4 |
| Atomaton Validate PR | `api repos/:repo/actions/runs/:n` | 4 |
| Atomaton Validate PR | `api repos/:repo/commits/3264fbd634fdc0e3413e30cc6986e1ecd516afba/check-runs` | 4 |
| Atomaton Validate PR | `api repos/:repo/commits/8744a8d4b452e379920baeaaeb569a4a64ca8a56/check-runs` | 4 |
| Atomaton Validate PR | `api repos/:repo/compare/87213a4e326d86b8ae61be770255ea34f90ce4fc...8744a8d4b452e379920baeaaeb569a4a64ca8a56` | 4 |
| Atomaton Validate PR | `api repos/:repo/rules/branches/main` | 4 |
| Atomaton Validate PR | `issue list` | 4 |
| Atomaton Validate PR | `workflow run` | 4 |
| Atomaton Validate PR | `api repos/:repo/actions/runs/:n/jobs` | 2 |
| Atomaton Validate PR | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 2 |
| Atomaton Validate PR | `api repos/:repo/check-runs` | 2 |
| Atomaton Validate PR | `api repos/:repo/check-runs/:n` | 2 |
| Atomaton Validate PR | `workflow view` | 2 |
| Atomaton Validate PR | `api repos/:repo/commits/3264fbd634fdc0e3413e30cc6986e1ecd516afba/statuses` | 1 |
| Atomaton Validate PR | `api repos/:repo/commits/8744a8d4b452e379920baeaaeb569a4a64ca8a56/statuses` | 1 |
| **Atomaton Runner** | (all) | 110 |
| Atomaton Runner | `api repos/:repo/issues/:n/comments` | 27 |
| Atomaton Runner | `api repos/:repo/issues/:n` | 24 |
| Atomaton Runner | `run list` | 12 |
| Atomaton Runner | `pr view` | 9 |
| Atomaton Runner | `api graphql` | 5 |
| Atomaton Runner | `api repos/:repo/pulls/:n/files` | 5 |
| Atomaton Runner | `api repos/:repo/rules/branches/main` | 3 |
| Atomaton Runner | `api rate_limit` | 2 |
| Atomaton Runner | `api repos/:repo/actions/runs/:n` | 2 |
| Atomaton Runner | `api repos/:repo/commits/3264fbd634fdc0e3413e30cc6986e1ecd516afba/check-runs` | 2 |
| Atomaton Runner | `api repos/:repo/issues/comments/:n` | 2 |
| Atomaton Runner | `api repos/:repo/pulls/:n` | 2 |
| Atomaton Runner | `workflow run` | 2 |
| Atomaton Runner | `api repos/:repo/actions/runs` | 1 |
| Atomaton Runner | `api repos/:repo/actions/runs/:n/jobs` | 1 |
| Atomaton Runner | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 1 |
| Atomaton Runner | `api repos/:repo/collaborators` | 1 |
| Atomaton Runner | `api repos/:repo/commits/8744a8d4b452e379920baeaaeb569a4a64ca8a56/check-runs` | 1 |
| Atomaton Runner | `api repos/:repo/compare/main...3264fbd634fdc0e3413e30cc6986e1ecd516afba` | 1 |
| Atomaton Runner | `api repos/:repo/issues/:n/labels` | 1 |
| Atomaton Runner | `api repos/:repo/pulls/:n/comments` | 1 |
| Atomaton Runner | `api repos/:repo/pulls/:n/reviews` | 1 |
| Atomaton Runner | `issue comment` | 1 |
| Atomaton Runner | `issue view` | 1 |
| Atomaton Runner | `label create` | 1 |
| Atomaton Runner | `pr list` | 1 |
| **Atomaton Patrol** | (all) | 53 |
| Atomaton Patrol | `api repos/:repo/actions/artifacts/:n/zip` | 22 |
| Atomaton Patrol | `api rate_limit` | 11 |
| Atomaton Patrol | `api graphql` | 5 |
| Atomaton Patrol | `api repos/:repo/actions/artifacts` | 4 |
| Atomaton Patrol | `api repos/:repo/issues` | 4 |
| Atomaton Patrol | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 2 |
| Atomaton Patrol | `api repos/:repo/issues/comments` | 2 |
| Atomaton Patrol | `issue list` | 2 |
| Atomaton Patrol | `api repos/:repo/actions/runs` | 1 |
| **Atomaton Update** | (all) | 21 |
| Atomaton Update | `api repos/:repo/issues/:n/comments` | 3 |
| Atomaton Update | `pr list` | 3 |
| Atomaton Update | `api repos/:repo/issues/:n` | 2 |
| Atomaton Update | `release download` | 2 |
| Atomaton Update | `api rate_limit` | 1 |
| Atomaton Update | `api repos/:repo` | 1 |
| Atomaton Update | `api repos/:repo/contents/.github/workflows/atomaton-pr-entry.yml` | 1 |
| Atomaton Update | `api repos/:repo/pulls/:n/files` | 1 |
| Atomaton Update | `api repos/:repo/releases/latest` | 1 |
| Atomaton Update | `issue comment` | 1 |
| Atomaton Update | `issue list` | 1 |
| Atomaton Update | `pr create` | 1 |
| Atomaton Update | `pr view` | 1 |
| Atomaton Update | `run list` | 1 |
| Atomaton Update | `workflow run` | 1 |
| **Atomaton Check** | (all) | 11 |
| Atomaton Check | `api repos/:repo/issues/:n` | 2 |
| Atomaton Check | `api repos/:repo/issues/:n/comments` | 2 |
| Atomaton Check | `api repos/:repo/actions/runs/:n/jobs` | 1 |
| Atomaton Check | `api repos/:repo/commits/:sha/branches-where-head` | 1 |
| Atomaton Check | `api repos/:repo/commits/8744a8d4b452e379920baeaaeb569a4a64ca8a56/check-runs` | 1 |
| Atomaton Check | `api repos/:repo/pulls/:n/files` | 1 |
| Atomaton Check | `pr view` | 1 |
| Atomaton Check | `run list` | 1 |
| Atomaton Check | `workflow run` | 1 |
| **Atomaton New Release** | (all) | 6 |
| Atomaton New Release | `api repos/:repo/releases/latest` | 2 |
| Atomaton New Release | `api rate_limit` | 1 |
| Atomaton New Release | `issue list` | 1 |
| Atomaton New Release | `pr list` | 1 |
| Atomaton New Release | `workflow run` | 1 |
| **Atomaton Deploy Entry** | (all) | 0 |

Total: 323 calls.

### By hour

| hour (UTC) | runs | calls | 304 | by workflow |
| --- | --- | --- | --- | --- |
| 2027-01-01 22:00 | 4 | 65 | 1 | Atomaton PR Closed: 6, Atomaton Patrol: 57, Atomaton New Release: 2 |
| 2027-01-01 23:00 | 3 | 46 | 0 | Atomaton Patrol: 44, Atomaton New Release: 2 |
| 2027-01-02 00:00 | 11 | 158 | 11 | Atomaton Patrol: 44, Atomaton New Release: 6, Atomaton Validate PR: 62, Atomaton PR Closed: 14, Atomaton Check: 10, Atomaton Deploy Entry: 0, Atomaton Update: 22 |
| 2027-01-02 01:00 | 3 | 60 | 0 | Atomaton Patrol: 58, Atomaton New Release: 2 |
| 2027-01-02 02:00 | 3 | 46 | 0 | Atomaton Patrol: 44, Atomaton New Release: 2 |
| 2027-01-02 03:00 | 14 | 323 | 51 | Atomaton Patrol: 53, Atomaton Validate PR: 122, Atomaton Check: 11, Atomaton New Release: 6, Atomaton Runner: 110, Atomaton Update: 21, Atomaton Deploy Entry: 0 |

### Quotas by hour

Lowest `remaining` / `limit` GitHub returned in the hour. Jobs read it now and then, not after every call, so the real low can be lower. `unknown`: not read in that hour. A quota is shared by everything that uses its token, so figures of two repositories are not to be added.

| hour (UTC) | github.token core | github.token graphql | github.token search | github.token code_search | ATOMATON_UPDATE_TOKEN core | ATOMATON_UPDATE_TOKEN graphql |
| --- | --- | --- | --- | --- | --- | --- |
| 2027-01-01 22:00 | 4935 / 5000 | 4979 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2027-01-01 23:00 | 4992 / 5000 | 4997 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2027-01-02 00:00 | 4991 / 5000 | 4996 / 5000 | 30 / 30 | 10 / 10 | 4944 / 5000 | 4960 / 5000 |
| 2027-01-02 01:00 | 4936 / 5000 | 4988 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2027-01-02 02:00 | 4991 / 5000 | 4996 / 5000 | 30 / 30 | 10 / 10 | unknown | unknown |
| 2027-01-02 03:00 | 4881 / 5000 | 4973 / 5000 | 30 / 30 | 10 / 10 | 4789 / 5000 | 4905 / 5000 |

### By run (latest 20)

| run | workflow / job | endpoint | calls | 304 | core.used Δ | graphql.used Δ |
| --- | --- | --- | --- | --- | --- | --- |
| **53226602899#1** |  |  | 37 | 0 | 25 | 0 |
| 53226602899 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53226602899 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53226602899 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53226602899 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53226602899 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53226602899 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 14 |  |  |  |
| 53226602899 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53226602899 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53226602899 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 53226602899 | Atomaton Patrol / dashboard | `api graphql` | 5 |  |  |  |
| 53226602899 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **53227243779#1** |  |  | 2 | 0 |  |  |
| 53227243779 | Atomaton New Release / notify | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 53227243779 | Atomaton New Release / notify | `issue list` | 1 |  |  |  |
| **53229871232#1** |  |  | 21 | 0 | 7 | 1 |
| 53229871232 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53229871232 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53229871232 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53229871232 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53229871232 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53229871232 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| 53229871232 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 3 |  |  |  |
| 53229871232 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53229871232 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53229871232 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| **53233033922#1** |  |  | 23 | 0 | 3 | 2 |
| 53233033922 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53233033922 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53233033922 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53233033922 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 53233033922 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53233033922 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53233033922 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53233033922 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53233033922 | Atomaton Patrol / dashboard | `api graphql` | 5 |  |  |  |
| 53233033922 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **53233865282#1** |  |  | 2 | 0 |  |  |
| 53233865282 | Atomaton New Release / notify | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 53233865282 | Atomaton New Release / notify | `issue list` | 1 |  |  |  |
| **53236226271#1** |  |  | 21 | 0 | 5 | 1 |
| 53236226271 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53236226271 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53236226271 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53236226271 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53236226271 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53236226271 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 3 |  |  |  |
| 53236226271 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53236226271 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53236226271 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 53236226271 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **53239272168#1** |  |  | 23 | 0 | 2 | 2 |
| 53239272168 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53239272168 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53239272168 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 53239272168 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53239272168 | Atomaton Patrol / patrol | `api repos/:repo/issues` | 4 |  |  |  |
| 53239272168 | Atomaton Patrol / patrol | `api rate_limit` | 3 |  |  |  |
| 53239272168 | Atomaton Patrol / patrol | `issue list` | 2 |  |  |  |
| 53239272168 | Atomaton Patrol / patrol | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53239272168 | Atomaton Patrol / dashboard | `api graphql` | 5 |  |  |  |
| 53239272168 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **53239963252#1** |  |  | 2 | 0 |  |  |
| 53239963252 | Atomaton New Release / notify | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 53239963252 | Atomaton New Release / notify | `issue list` | 1 |  |  |  |
| **53241534673#1** |  |  | 4 | 0 |  |  |
| 53241534673 | Atomaton New Release / notify | `api rate_limit` | 1 |  |  |  |
| 53241534673 | Atomaton New Release / notify | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 53241534673 | Atomaton New Release / notify | `pr list` | 1 |  |  |  |
| 53241534673 | Atomaton New Release / notify | `workflow run` | 1 |  |  |  |
| **53241578723#1** |  |  | 0 | 0 |  |  |
| **53241553581#1** |  |  | 21 | 1 |  |  |
| 53241553581 | Atomaton Update / update | `api repos/:repo/issues/:n/comments` | 3 |  |  |  |
| 53241553581 | Atomaton Update / update | `pr list` | 3 |  |  |  |
| 53241553581 | Atomaton Update / update | `api repos/:repo/issues/:n` | 2 |  |  |  |
| 53241553581 | Atomaton Update / update | `release download` | 2 |  |  |  |
| 53241553581 | Atomaton Update / update | `api rate_limit` | 1 |  |  |  |
| 53241553581 | Atomaton Update / update | `api repos/:repo` | 1 |  |  |  |
| 53241553581 | Atomaton Update / update | `api repos/:repo/contents/.github/workflows/atomaton-pr-entry.yml` | 1 |  |  |  |
| 53241553581 | Atomaton Update / update | `api repos/:repo/pulls/:n/files` | 1 |  |  |  |
| 53241553581 | Atomaton Update / update | `api repos/:repo/releases/latest` | 1 |  |  |  |
| 53241553581 | Atomaton Update / update | `issue comment` | 1 |  |  |  |
| 53241553581 | Atomaton Update / update | `issue list` | 1 |  |  |  |
| 53241553581 | Atomaton Update / update | `pr create` | 1 |  |  |  |
| 53241553581 | Atomaton Update / update | `pr view` | 1 |  |  |  |
| 53241553581 | Atomaton Update / update | `run list` | 1 |  |  |  |
| 53241553581 | Atomaton Update / update | `workflow run` | 1 |  |  |  |
| **53241587993#1** |  |  | 19 | 1 |  |  |
| 53241587993 | Atomaton Validate PR / machinery | `release download` | 2 |  |  |  |
| 53241587993 | Atomaton Validate PR / machinery | `api repos/:repo/compare/87213a4e326d86b8ae61be770255ea34f90ce4fc...8744a8d4b452e379920baeaaeb569a4a64ca8a56` | 1 |  |  |  |
| 53241587993 | Atomaton Validate PR / machinery | `pr view` | 1 |  |  |  |
| 53241587993 | Atomaton Validate PR / validate | `release download` | 3 |  |  |  |
| 53241587993 | Atomaton Validate PR / validate | `api repos/:repo/commits/8744a8d4b452e379920baeaaeb569a4a64ca8a56/check-runs` | 2 |  |  |  |
| 53241587993 | Atomaton Validate PR / validate | `pr view` | 2 |  |  |  |
| 53241587993 | Atomaton Validate PR / validate | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 1 |  |  |  |
| 53241587993 | Atomaton Validate PR / validate | `api repos/:repo/check-runs` | 1 |  |  |  |
| 53241587993 | Atomaton Validate PR / validate | `api repos/:repo/compare/87213a4e326d86b8ae61be770255ea34f90ce4fc...8744a8d4b452e379920baeaaeb569a4a64ca8a56` | 1 |  |  |  |
| 53241587993 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n/comments` | 1 |  |  |  |
| 53241587993 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 53241587993 | Atomaton Validate PR / validate | `issue list` | 1 |  |  |  |
| 53241587993 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
| 53241587993 | Atomaton Validate PR / validate | `workflow view` | 1 |  |  |  |
| **53241723253#1** |  |  | 11 | 1 |  |  |
| 53241723253 | Atomaton Check / atomaton-check | `api repos/:repo/commits/:sha/branches-where-head` | 1 |  |  |  |
| 53241723253 | Atomaton Check / signal-validation | `api repos/:repo/issues/:n` | 2 |  |  |  |
| 53241723253 | Atomaton Check / signal-validation | `api repos/:repo/issues/:n/comments` | 2 |  |  |  |
| 53241723253 | Atomaton Check / signal-validation | `api repos/:repo/actions/runs/:n/jobs` | 1 |  |  |  |
| 53241723253 | Atomaton Check / signal-validation | `api repos/:repo/commits/8744a8d4b452e379920baeaaeb569a4a64ca8a56/check-runs` | 1 |  |  |  |
| 53241723253 | Atomaton Check / signal-validation | `api repos/:repo/pulls/:n/files` | 1 |  |  |  |
| 53241723253 | Atomaton Check / signal-validation | `pr view` | 1 |  |  |  |
| 53241723253 | Atomaton Check / signal-validation | `run list` | 1 |  |  |  |
| 53241723253 | Atomaton Check / signal-validation | `workflow run` | 1 |  |  |  |
| **53241808998#1** |  |  | 33 | 8 |  |  |
| 53241808998 | Atomaton Validate PR / machinery | `release download` | 2 |  |  |  |
| 53241808998 | Atomaton Validate PR / machinery | `api repos/:repo/compare/87213a4e326d86b8ae61be770255ea34f90ce4fc...8744a8d4b452e379920baeaaeb569a4a64ca8a56` | 1 |  |  |  |
| 53241808998 | Atomaton Validate PR / machinery | `pr view` | 1 |  |  |  |
| 53241808998 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n/comments` | 10 |  |  |  |
| 53241808998 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n` | 3 |  |  |  |
| 53241808998 | Atomaton Validate PR / validate | `pr view` | 3 |  |  |  |
| 53241808998 | Atomaton Validate PR / validate | `release download` | 3 |  |  |  |
| 53241808998 | Atomaton Validate PR / validate | `api repos/:repo/commits/8744a8d4b452e379920baeaaeb569a4a64ca8a56/check-runs` | 2 |  |  |  |
| 53241808998 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n` | 1 |  |  |  |
| 53241808998 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n/jobs` | 1 |  |  |  |
| 53241808998 | Atomaton Validate PR / validate | `api repos/:repo/check-runs/:n` | 1 |  |  |  |
| 53241808998 | Atomaton Validate PR / validate | `api repos/:repo/commits/8744a8d4b452e379920baeaaeb569a4a64ca8a56/statuses` | 1 |  |  |  |
| 53241808998 | Atomaton Validate PR / validate | `api repos/:repo/compare/87213a4e326d86b8ae61be770255ea34f90ce4fc...8744a8d4b452e379920baeaaeb569a4a64ca8a56` | 1 |  |  |  |
| 53241808998 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 53241808998 | Atomaton Validate PR / validate | `issue list` | 1 |  |  |  |
| 53241808998 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
| **53242129106#1** |  |  | 7 | 0 |  |  |
| 53242129106 | Atomaton Validate PR / machinery | `release download` | 2 |  |  |  |
| 53242129106 | Atomaton Validate PR / machinery | `api repos/:repo/compare/87213a4e326d86b8ae61be770255ea34f90ce4fc...3264fbd634fdc0e3413e30cc6986e1ecd516afba` | 1 |  |  |  |
| 53242129106 | Atomaton Validate PR / machinery | `pr view` | 1 |  |  |  |
| 53242129106 | Atomaton Validate PR / validate | `api repos/:repo/compare/87213a4e326d86b8ae61be770255ea34f90ce4fc...3264fbd634fdc0e3413e30cc6986e1ecd516afba` | 1 |  |  |  |
| 53242129106 | Atomaton Validate PR / validate | `pr view` | 1 |  |  |  |
| 53242129106 | Atomaton Validate PR / validate | `release download` | 1 |  |  |  |
| **53242232010#1** |  |  | 19 | 1 |  |  |
| 53242232010 | Atomaton Validate PR / machinery | `release download` | 2 |  |  |  |
| 53242232010 | Atomaton Validate PR / machinery | `api repos/:repo/compare/87213a4e326d86b8ae61be770255ea34f90ce4fc...3264fbd634fdc0e3413e30cc6986e1ecd516afba` | 1 |  |  |  |
| 53242232010 | Atomaton Validate PR / machinery | `pr view` | 1 |  |  |  |
| 53242232010 | Atomaton Validate PR / validate | `release download` | 3 |  |  |  |
| 53242232010 | Atomaton Validate PR / validate | `api repos/:repo/commits/3264fbd634fdc0e3413e30cc6986e1ecd516afba/check-runs` | 2 |  |  |  |
| 53242232010 | Atomaton Validate PR / validate | `pr view` | 2 |  |  |  |
| 53242232010 | Atomaton Validate PR / validate | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 1 |  |  |  |
| 53242232010 | Atomaton Validate PR / validate | `api repos/:repo/check-runs` | 1 |  |  |  |
| 53242232010 | Atomaton Validate PR / validate | `api repos/:repo/compare/87213a4e326d86b8ae61be770255ea34f90ce4fc...3264fbd634fdc0e3413e30cc6986e1ecd516afba` | 1 |  |  |  |
| 53242232010 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n/comments` | 1 |  |  |  |
| 53242232010 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 53242232010 | Atomaton Validate PR / validate | `issue list` | 1 |  |  |  |
| 53242232010 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
| 53242232010 | Atomaton Validate PR / validate | `workflow view` | 1 |  |  |  |
| **53241932418#1** |  |  | 110 | 26 | 28 | 9 |
| 53241932418 | Atomaton Runner / run | `api repos/:repo/issues/:n/comments` | 27 |  |  |  |
| 53241932418 | Atomaton Runner / run | `api repos/:repo/issues/:n` | 24 |  |  |  |
| 53241932418 | Atomaton Runner / run | `run list` | 12 |  |  |  |
| 53241932418 | Atomaton Runner / run | `pr view` | 9 |  |  |  |
| 53241932418 | Atomaton Runner / run | `api graphql` | 5 |  |  |  |
| 53241932418 | Atomaton Runner / run | `api repos/:repo/pulls/:n/files` | 5 |  |  |  |
| 53241932418 | Atomaton Runner / run | `api repos/:repo/rules/branches/main` | 3 |  |  |  |
| 53241932418 | Atomaton Runner / run | `api rate_limit` | 2 |  |  |  |
| 53241932418 | Atomaton Runner / run | `api repos/:repo/actions/runs/:n` | 2 |  |  |  |
| 53241932418 | Atomaton Runner / run | `api repos/:repo/commits/3264fbd634fdc0e3413e30cc6986e1ecd516afba/check-runs` | 2 |  |  |  |
| 53241932418 | Atomaton Runner / run | `api repos/:repo/issues/comments/:n` | 2 |  |  |  |
| 53241932418 | Atomaton Runner / run | `api repos/:repo/pulls/:n` | 2 |  |  |  |
| 53241932418 | Atomaton Runner / run | `workflow run` | 2 |  |  |  |
| 53241932418 | Atomaton Runner / run | `api repos/:repo/actions/runs` | 1 |  |  |  |
| 53241932418 | Atomaton Runner / run | `api repos/:repo/actions/runs/:n/jobs` | 1 |  |  |  |
| 53241932418 | Atomaton Runner / run | `api repos/:repo/actions/workflows/atomaton-check.yml/runs` | 1 |  |  |  |
| 53241932418 | Atomaton Runner / run | `api repos/:repo/collaborators` | 1 |  |  |  |
| 53241932418 | Atomaton Runner / run | `api repos/:repo/commits/8744a8d4b452e379920baeaaeb569a4a64ca8a56/check-runs` | 1 |  |  |  |
| 53241932418 | Atomaton Runner / run | `api repos/:repo/compare/main...3264fbd634fdc0e3413e30cc6986e1ecd516afba` | 1 |  |  |  |
| 53241932418 | Atomaton Runner / run | `api repos/:repo/issues/:n/labels` | 1 |  |  |  |
| 53241932418 | Atomaton Runner / run | `api repos/:repo/pulls/:n/comments` | 1 |  |  |  |
| 53241932418 | Atomaton Runner / run | `api repos/:repo/pulls/:n/reviews` | 1 |  |  |  |
| 53241932418 | Atomaton Runner / run | `issue comment` | 1 |  |  |  |
| 53241932418 | Atomaton Runner / run | `issue view` | 1 |  |  |  |
| 53241932418 | Atomaton Runner / run | `label create` | 1 |  |  |  |
| 53241932418 | Atomaton Runner / run | `pr list` | 1 |  |  |  |
| **53242338567#1** |  |  | 0 | 0 |  |  |
| **53242407805#1** |  |  | 30 | 0 | 25 | 1 |
| 53242407805 | Atomaton Patrol / prune-rescue | `api repos/:repo/git/matching-refs/heads/atomaton/rescue/` | 1 |  |  |  |
| 53242407805 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts/:n/zip` | 22 |  |  |  |
| 53242407805 | Atomaton Patrol / collect | `api rate_limit` | 2 |  |  |  |
| 53242407805 | Atomaton Patrol / collect | `api repos/:repo/actions/artifacts` | 2 |  |  |  |
| 53242407805 | Atomaton Patrol / collect | `api repos/:repo/issues/comments` | 1 |  |  |  |
| 53242407805 | Atomaton Patrol / dashboard | `api rate_limit` | 2 |  |  |  |
| **53242468864#1** |  |  | 44 | 13 |  |  |
| 53242468864 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n/comments` | 11 |  |  |  |
| 53242468864 | Atomaton Validate PR / validate | `run list` | 8 |  |  |  |
| 53242468864 | Atomaton Validate PR / validate | `api graphql` | 4 |  |  |  |
| 53242468864 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n` | 3 |  |  |  |
| 53242468864 | Atomaton Validate PR / validate | `api repos/:repo/issues/:n` | 3 |  |  |  |
| 53242468864 | Atomaton Validate PR / validate | `pr view` | 3 |  |  |  |
| 53242468864 | Atomaton Validate PR / validate | `release download` | 3 |  |  |  |
| 53242468864 | Atomaton Validate PR / validate | `api repos/:repo/commits/3264fbd634fdc0e3413e30cc6986e1ecd516afba/check-runs` | 2 |  |  |  |
| 53242468864 | Atomaton Validate PR / validate | `api repos/:repo/actions/runs/:n/jobs` | 1 |  |  |  |
| 53242468864 | Atomaton Validate PR / validate | `api repos/:repo/check-runs/:n` | 1 |  |  |  |
| 53242468864 | Atomaton Validate PR / validate | `api repos/:repo/commits/3264fbd634fdc0e3413e30cc6986e1ecd516afba/statuses` | 1 |  |  |  |
| 53242468864 | Atomaton Validate PR / validate | `api repos/:repo/compare/87213a4e326d86b8ae61be770255ea34f90ce4fc...3264fbd634fdc0e3413e30cc6986e1ecd516afba` | 1 |  |  |  |
| 53242468864 | Atomaton Validate PR / validate | `api repos/:repo/rules/branches/main` | 1 |  |  |  |
| 53242468864 | Atomaton Validate PR / validate | `issue list` | 1 |  |  |  |
| 53242468864 | Atomaton Validate PR / validate | `workflow run` | 1 |  |  |  |
