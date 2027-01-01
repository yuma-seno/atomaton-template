def sub(p, old, new, count=1):
    s = open(p).read()
    assert s.count(old) == count, (p, old, s.count(old))
    open(p, 'w').write(s.replace(old, new))

sub('agent-definitions/designer.md',
    "spends is the one `actions/checkout` left in the checkout's own `.git/config`.",
    "spends is the run's `GH_TOKEN`, which the server declares; no checkout keeps one.")

p = 'agent-definitions/reviewer.md'
lines = open(p).read().split('\n')
i = [n for n, l in enumerate(lines) if l.startswith('| `checks-missing` |')]
assert len(i) == 1
lines[i[0]] = "| `checks-missing` | a required check has not run on the head commit | do not retry the merge: call `hand_off_after_ci` with `on_green=\"reviewer\"`, `on_red` naming the agent the body's `Opened by` line names (`reviewer` when it names none), and a `report` saying which check is missing. It waits for CI on the head, then starts that agent. Do not write a `/reviewer` line instead: it can start you before any check exists |"
open(p, 'w').write('\n'.join(lines))
# "the same" pointed at the row above, whose ending is no longer this one.
sub(p, "| the same: report which one and end, with", "| report which one and end, with")

import glob
for p in sorted(glob.glob('delegates/*/tools.yaml')):
    s = open(p).read()
    n = s.count('      - run\n')
    assert n >= 1 and n == s.count('${ATOMATON_MACHINERY_ROOT:-.}'), p
    s = s.replace('      - run\n', '      - --config=/dev/null\n      - --no-env-file\n      - run\n')
    s = s.replace('${ATOMATON_MACHINERY_ROOT:-.}', '${ATOMATON_MACHINERY_ROOT}')
    open(p, 'w').write(s)

p = 'skills/delivery/pipeline-setup/SKILL.md'
sub(p, "environment:\n  setup_commands:\n    - bun install", "environment:\n  system_commands: []\n  setup_commands:\n    - bun install")
sub(p, "**A pull request that adds a dependency needs nothing extra.**", "`system_commands` run first, with `sudo`, in the default branch's tree: system\npackages, global installs, writes to `$HOME`, `$GITHUB_ENV` or `$GITHUB_PATH`.\n`setup_commands` installs what a tree declares and, in an agent run, has none of\nthose.\n\n**A pull request that adds a dependency needs nothing extra.**")
sub(p, "System packages belong here too, and only here.", "System packages belong in `system_commands`, and only there.")

sub('skills/design/explainer-video/scripts/deps.mjs', "`environment.setup_commands` for a run", "`environment.system_commands` for a run")

p = 'skills/engineering/environment/SKILL.md'
sub(p, "and `environment.setup_commands` is read from the default branch.", "and `environment` is read from the default branch.")
sub(p, "  setup_commands:\n    - sudo apt-get install -y libpq-dev\n    - bun install", "  system_commands:\n    - sudo apt-get install -y libpq-dev\n  setup_commands:\n    - bun install")
sub(p, "`setup_commands` run on every job. Something", "The two are separate stages. `system_commands` run first, with `sudo`, in the\ndefault branch's tree. `setup_commands` run after them in the work tree; in an\nagent run they have no `sudo` and cannot write `$HOME`, `$GITHUB_ENV` or\n`$GITHUB_PATH`. So a system package, a global install, or anything writing those\ngoes in `system_commands`. A `setup_commands` line that does one of those is\nmoved, not rewritten to get around it.\n\nBoth run on every job. Something")
sub(p, "**`reload_environment`.** It re-runs `environment.setup_commands` as a\nprivileged step against your current work tree, then starts a new run.", "**`reload_environment`.** It runs both stages again, `setup_commands` against\nyour current work tree, then starts a new run.")
sub(p, "The check job runs\n`environment.setup_commands` and nothing else,", "The check job runs\nthe `environment` commands and nothing else,")
