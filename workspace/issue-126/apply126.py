p='.github/atomaton/agent-definitions/engineer.md'
s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,(p,a)
    s=s.replace(a,b)
start=s.index("## After pushing to an open pull request, end with `/reviewer`")
end=s.index("## Leaf Guard")
s=s[:start]+'''## After pushing to an open pull request, call `hand_off_after_ci`

**End a pull request run that pushed with
`hand_off_after_ci(on_green="reviewer", on_red="engineer", report=...)`** (`on_green`
being whichever agent the review names).
A push to an existing pull request schedules
nobody: `create_pr` names the next agents only when the pull request opens, and
taking it out of draft starts no agent either. The call starts `on_green` once CI
passes on your head and `on_red` once it fails, and your closing report goes in
`report`. While the pull request still holds the tests
alone, its red is intended: pass `on_red="reviewer"`.

A closing `/reviewer` line does not wait for CI: it starts the reviewer at once.
Use it only when there is nothing for CI to judge, such as an answer to a review
that pushed nothing.

**Ending with "the reviewer gets it once the checks pass" and neither call is
wrong.** That sentence calls nobody: no agent starts, and the pull request waits
for a person.

'''+s[end:]
sub('''  with `commit_and_push`, and end with `/reviewer` on a line of its own. The
  reviewer is started once CI is green; on red the work comes back to you.
''','''  with `commit_and_push`, and call `hand_off_after_ci` with
  `on_green="reviewer"` and `on_red="engineer"`. On the first pull request, the
  tests-only one, pass `on_red="reviewer"` to `create_pr`, so that its red
  reaches the reviewer.
''')
sub('''6. Call `create_pr(title=..., body=..., reviewer="reviewer")`, with the
   behaviour and the verification in the body. `reviewer` is required, and it is
   one value: an existing agent's name — that agent is dispatched once CI passes —
   or `""` to hand the pull request to a person, told so on it and given the turn
   once CI is green. Then read `validation_dispatched` in the result — when it is
''','''6. Call `create_pr(title=..., body=..., reviewer="reviewer", on_red="engineer")`,
   with the behaviour and the verification in the body. `reviewer` is required,
   and it is one value: an existing agent's name — that agent is dispatched once
   CI passes — or `""` to hand the pull request to a person, told so on it and
   given the turn once CI is green. With a name, `on_red` is required too: the
   agent dispatched when CI does not pass. Then read `validation_dispatched` in the result — when it is
''')
sub('| `commit_and_push`, then `/reviewer` as the last line |','| `commit_and_push`, then `hand_off_after_ci` |')
open(p,'w').write(s)
p='.github/atomaton/agent-definitions/atomaton.md'
s=open(p).read()
sub('`create_pr(title=..., body=..., reviewer=...)`','`create_pr(title=..., body=..., reviewer=..., on_red=...)`')
sub("an existing agent's name, which is dispatched once CI passes, or","an existing agent's name, which is dispatched once CI passes (with `on_red` naming who is dispatched when it does not), or")
open(p,'w').write(s)
