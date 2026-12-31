### `.github/atomaton/README.md`

- このディレクトリは利用者（プロジェクト）のものであり、編集してよいのは主に `config.yaml` と `models.yaml`。`.github/atomaton-runtime/` と `.github/workflows/` は生成物でアップグレード時に置き換わるため編集対象外とし、表で `config.yaml`・`models.yaml`・`agent-definitions/`・`prompt-template.md`・`skills/`・`rulesets/main.json`・`delegates/`・`scripts/` の各パスの役割を定義している。
- 同梱のエージェントは `atomaton`・`engineer`・`reviewer`・`architect`・`auditor`・`designer` の6種、同梱スキルは `skills/<category>/<skill-name>/SKILL.md` の形で、表に19種（`environment`、`testing`、`japanese` など）として一覧化されている。
- ツールサーバーは `files`、`files_readonly`、`shell`、`github`、`github_public`、`web`、`search`、`atomaton`、`attachments`、`atomaton_env`、`delegate`、`delegate_readonly` の一覧で、`delegate` 系を書き込み用と読み取り専用の2系統に分けるのは、書き込み可能なサーバーを読み取り専用のエージェントに渡さないための閉じ込め（confinement）であり、各ペアの2つ目のフォルダ（`_large`）は、委譲された課題が無料枠で扱える唯一の場所だから存在する、と説明している（`README.md:155-158`）。

### `.github/atomaton/config.yaml`

- プロジェクトの全設定を1ファイルにまとめたもので、`base_branch` は空（既定ブランチ）、`environment.setup_commands` は空、`max_reloads` は 3。`checks.jobs` には `secrets` という1ジョブだけがあり、`scan-secrets.ts` を実行する（`config.yaml:52-54`）。`deploy` の `on_merge`・`on_tag`・`on_demand` はいずれも空リスト。
- `merge.policy` は `auto`（エージェントがマージしてよい）、`merge.governed_paths` は `.github/**`、`merge.gates` は空。`update.on_new_release` は `pr`、`update.detection_scope` は値として `all`（`config.yaml:175`）だが、直前のコメントは「テンプレートは `marked` を同梱する」と書いており、値とコメントが食い違っている。
- `chain.after_runs_without_change` は 2、`patrol.mode` は `on`、`agents.on_config_finding` は `engineer`、`agents.on_agent_issue` は `atomaton`。`tools.secrets` は空、`tools.servers` は `{}`、`tools.watch` は `{}` で、追加のツールサーバーやフックは定義されていない。

### `.github/atomaton/models.yaml`

- 各エージェントと delegate ごとに、`provider` と `model` の優先順リストを定義している。対象は `architect`・`atomaton`・`auditor`・`designer`・`engineer`・`reviewer`・`delegate`・`delegate_large`・`delegate_readonly`・`delegate_readonly_large` の計10エントリで、すべて `vision: true`。各リストは `antigravity` → `claude-code` → `orcarouter` → `openrouter` の順。
- 使われるモデルは役割で異なる：`architect` と `reviewer` は `claude-code` で `opus`、OrcaRouter/OpenRouter で `anthropic/claude-sonnet-5.6`（`architect` の antigravity は `gemini-4-neon-high`、`reviewer` は `gemini-4-carbon-high`）。`atomaton`・`auditor`・`engineer` は antigravity の `gemini-helium-high`、`claude-code` の `sonnet`、OrcaRouter/OpenRouter の `deepseek/deepseek-v4.1-flash-1214`。`designer` は antigravity の `gemini-4-carbon-medium` で、残りは同じ `sonnet`／`deepseek`。4つの delegate は antigravity の `gemini-helium-medium`、`claude-code` の `haiku`、`deepseek-v4.1-flash-1214`。
- `delegate` と `delegate_large` の行は、OrcaRouter のセッションヘッダ値を除けば同一である。全行の `context_limit` は 200000。`api: responses` は `auditor`・`designer`・`engineer` の OrcaRouter/OpenRouter 行にだけ付き、`architect`・`atomaton`・`reviewer` と4つの delegate には付かない。`extra_headers` の `X-OrcaRouter-Session-Id` は OrcaRouter 行に、エージェント名（delegate 系は `atomaton-delegate_large` のようなフォルダ名）を値として付けている。

### `.github/atomaton/rulesets/main.json`

- GitHub のブランチ保護ルールセット `main` で、`target` は `branch`、`enforcement` は `active`、対象は `~DEFAULT_BRANCH`、`bypass_actors` は空。
- ルールは、削除の禁止（`deletion`）、非 fast-forward の禁止（`non_fast_forward`）、プルリクエストのみでのマージ（許可されるマージ方式は `merge` のみ）、承認者数 0 件、コードオーナーレビューなし、そして必須ステータスチェック `atomaton-check`（strict ではない）の計4種。
- 必須レビュー数が 0 のため、マージを止めるのは `atomaton-check` という状態チェックだけである。

### `.github/atomaton/agent-definitions/architect.md`

- `architect` の定義で、判断が導けないときに方針を決めて文書化する役割であり、「何も構築しない」と明記している（`architect.md:37-39`）。frontmatter の `knows_about` は `atomaton`・`engineer`・`reviewer`。
- `mcp_servers` は `github_public`・`search`・`files_readonly`・`delegate_readonly` の4つで、書き込みを持つサーバーはない。コメントは、高価なモデルのためファイルを直接読むより読み取り専用の delegate に要約させることを推奨し、`delegate`（書き込み版）を使わない理由を述べている。
- 本文は、スレッドを先に読むこと、目的を勝手に決めないこと、誤った前提（修正案の指定など）は訂正すること、一つの決定案と代替案・除外するものを示すこと、不確かな点を明記することを求め、結果は `/atomaton` へ戻す行で終わる。「Outcome」表は5つの状況ごとの終わり方を定める。

### `.github/atomaton/agent-definitions/atomaton.md`

- `atomaton` は利用者が最初に呼ぶエージェントで、依頼を回答・1つのリーフの引き渡し・サブイシューへの分解のいずれかに振り分ける。「Decompose First」を原則とし、リーフ条件（単一責任、観測可能な受け入れ基準、既知の境界、未解決の設計判断がないこと、独立した1PRで検証できること、など）を満たさない限り `atomaton` に割り当てる。
- 設計判断は `architect`、セキュリティ監査は `on-demand-audit` スキルに従って領域ごとに `auditor` のサブイシューへ切り、実装は `engineer` へ `/engineer` 行で渡す。画像は `designer`、添付ファイルは `attachments`、環境の欠落は `create_root_issue` で `environment` 欠陥として起票するなど、詳細な規則が続く。
- `mcp_servers` は `files`・`shell`・`github`・`web`・`github_public`・`search`・`atomaton`・`attachments`・`delegate`（書き込み版）の9つ。本文後半は、再入時の処理（子の状態確認、未起動の子のみ起動、`create_pr` でのデリバリ）、`return_to_parent` で戻った子の扱い、非交渉のルール（起動前に commit_and_push すること等）を定める（`atomaton.md:218-260`）。

### `.github/atomaton/agent-definitions/auditor.md`

- `auditor` は要求された1領域のセキュリティ監査だけを行い、ファイルもブランチもプルリクエストもマージも変更しない。起票は行わず、報告はこの実行の最後のメッセージとして返す。「Outcome」表は、親を持つサブイシューなら `request_close_issue` で報告を親に渡し、人が起票したイシューなら報告だけで終える、と定める。
- `mcp_servers` は `files_readonly`・`shell`（スキャナ実行用、ただし書き込み不可の運用）・`github`・`web`（勧告の検証）・`github_public`・`search`・`delegate_readonly`（読み取り専用の委譲）・`atomaton_env`（`reload_environment` のみで `launch_sub_agent` は不可）の8つ。
- 本文は、`on-demand-audit` スキルを最初に読むこと、`gh-actions-surface` と `agent-prompt-surface` は該当領域がある場合に読むこと、スキャナを新たにインストールしないこと、できなかった検査は明記することを求める。重大度の高い指摘（生きた認証情報や即時に悪用できる弱点）を報告の冒頭に置くことも規定している。

### `.github/atomaton/agent-definitions/designer.md`

- `designer` は、マスコット・ロゴ・アイコン・パレットなどの視覚成果物を SVG で作り、必要なら描画した PNG と共に `publish_draft` で公開する。本文は、設計意図を先に短く述べ、`vector-design` スキルを読み、`/tmp/atomaton-workspace/design/<name>.svg` に書き、描画して確認し、修正は PNG ではなく SVG に対して行い、最後に公開する、という手順を定める。
- `mcp_servers` は `files`・`shell`・`web`・`github_public`・`search`・`attachments`・`github`・`atomaton_env` の8つ。コメントは、描画用とAI画像生成用のサーバーはテンプレートでは同梱されておらず、プロジェクトが `tools.servers` に定義した場合にだけ名前を加える、と説明している（`designer.md:12-20`）。
- 本文の後半は、ブランドの色や名前を決めないこと、リポジトリにアセットをコミットしないこと（指定がない限り）を規定し、「Outcome」表は、ブリーフが不足していれば `/atomaton` に戻し、成果物がリポジトリのファイルなら PR を開いて `reviewer` を指名する、と定める。ファイルは `designer.md:132-134` まで続く。

### `.github/atomaton/agent-definitions/engineer.md`

- `engineer` は1つのリーフタスクを実装し、検証して PR を開く役割で、最後の行は単独の `/reviewer` でなければならないと規定する（`engineer.md:41-52`）。リーフでなければ編集せず `/atomaton` で始める。
- 振る舞いを変える変更は、まず「Tests only — implementation to follow.」の一文を含む PR としてテストだけをコミットし、CI を意図的に赤にして `reviewer` に確認させる。振る舞いを変えないリファクタリングは既存テストの緑を証拠とする。`testing` と `object-design` のスキルを読むことも求める。
- `mcp_servers` は `files`・`shell`・`github`・`github_public`・`web`・`search`・`attachments`・`atomaton_env`・`delegate`（書き込み版）の9つ。後半はツール制約（`commit_and_push`、`sync_branch`、競合解決、ビルド生成物を手で編集しないこと）、コメントの書き方（コードは「how」、テストは「what」、コミットは「why」、コメントは「why not」）、「Outcome」表を定める。

### `.github/atomaton/agent-definitions/reviewer.md`

- `reviewer` はプルリクエストの品質ゲートで、マージを阻む具体的な欠陥だけを探し、範囲を広げない。差分は会話にある分を使い、切り詰められている場合は `get_pr_diff` で全体を読み切ること、レビューのラウンド数を数えること（5回以上なら収束していないとして人に渡す）、読んだファイルを冒頭に書くことを求める。
- 必須チェックとして、削除されたもの（キー、ファイル、シンボル）は利用者を検索すること、エージェント定義や `tools.servers` の変更は全定義を読むこと、生成物の直接編集、ワークフローの変更、一時的なファイル（`/tmp` などのスクラッチ）の混入、テストや新規コードの規則違反、四種類のセキュリティ上の変更を確認する。
- `mcp_servers` は `files_readonly`・`github`・`web`・`github_public`・`search`・`delegate_readonly`（読み取り専用の委譲）の6つで、書き込み系はない。判定は `check_merge_readiness` の結果に基づき、ブロッカーごとの対応表（`checks-failing`、`conflicting`、`behind`、`draft` など）に従って、`merge_pr` を呼ぶか、`Opened by` のエージェントへ `/<name>` 行で差し戻すか、人に委ねる。

### `.github/atomaton/delegates/delegate/agent.md`

- 書き込み可能な委譲先（sub-run）の役割定義で、読み取り・検索・ファイル編集・コマンド実行を行う。frontmatter は `name: delegate`、`knows_about: []`、`mcp_servers` は `files` と `shell` の2つ。GitHub・`atomaton`・`delegate` のツールは持たず、再委譲もできない。
- 本文は「無料枠（free tier）で動き、上限はすべてのエージェントと共有される」と述べ、プロンプトが大きすぎれば応答前に拒否され、それは課題が合わないという答えだと説明する。範囲を勝手に小さくしないことも指示する。
- 作業手順（読んでから書く、依頼された変更だけをする、何をしたかと確認できなかったことを報告する）と、答えとして報告することを規定する。本文は `delegate_large` とほぼ同じで、違いは無料枠に関する段落だけである。frontmatter には provider も model も書かれていない（`models.yaml` が選ぶ）。

### `.github/atomaton/delegates/delegate/tools.yaml`

- この sub-run が起動するツールサーバーを定義する。`files` は `bun run` で `files.ts` を `--mode readwrite` により起動し、`shell` は `shell.ts` を起動して `request_timeout_secs` を 3600 とし、`before_tool` に `./hooks/delegate-shell-guard.ts` を指定している（`tools.yaml:47-72`）。
- 両サーバーとも `unprefixed: true` で、ツール名は `read` や `bash` のように接頭辞なしで提示される。`watch` は `{}` で、`files-guard` と `workspace-guard` は意図して含めていない（コメントで理由を説明）。
- `defaults.yaml` から選ぶのではなく、この独立ファイルが sub-run の全サーバー定義であることをコメントが述べている。GitHub・web・`atomaton`・`delegate` のサーバーは含まれない。

### `.github/atomaton/delegates/delegate_large/agent.md`

- `delegate` と同じ作業を行う、課金されるモデル（上限なし）の委譲先の定義。`name: delegate_large`、`knows_about: []`、`mcp_servers` は `files` と `shell` の2つで、`delegate` と同じ。
- 本文は、無料枠の拒否を受けた後、または課題が明らかに大きい場合にだけ呼ばれるべきだと述べる。無料枠に関する段落を除けば `delegate/agent.md` と同じ内容で、作業手順と報告の書き方も同じ。
- `description` は「同じ作業を、上限のないモデルで」と述べる。`mcp_servers` の直前のコメントは `delegate` とほぼ同じで、`tools.yaml` との整合を求める。

### `.github/atomaton/delegates/delegate_large/tools.yaml`

- `delegate/tools.yaml` と内容が同一である（`diff` の終了コード 0 で確認）。`files` を `--mode readwrite` で、`shell` を `delegate-shell-guard.ts` 付き、`request_timeout_secs: 3600` で起動する。
- 違いはない。ファイル先頭のコメントも同じ文面で、`delegate` と `delegate_large` の区別はモデル（`models.yaml`）側でのみ行われ、ツールの範囲は同じであることを示している。
- サーバーは `files` と `shell` の2つで、`watch: {}`、GitHub・web・`atomaton`・`delegate` は含まれない。

### `.github/atomaton/delegates/delegate_readonly/agent.md`

- 読み取り専用の委譲先の定義で、`name: delegate_readonly`、`knows_about: []`、`mcp_servers` は `files_readonly` の1つだけ。`shell` を持たないのは、シェルが書き込みの手段になるためである（コメント）。
- 本文は、無料枠を使うこと、拒否は課題が合わないという答えであること、変更を求められても変更せず「何をどこに変えるか」を記述して返すことを規定する。読み取り範囲の制限が強調されている。
- 作業手順は「必要なものだけを読む」を含み、読んだものは毎ターン再送されるため不要な読みはコストになる、と説明する。報告は「ファイルと行、名前、該当箇所」を求める。

### `.github/atomaton/delegates/delegate_readonly/tools.yaml`

- 読み取り専用 sub-run のツールサーバーは `files_readonly` の1つだけで、`files.ts` を `--mode readonly` で起動する（`tools.yaml:25-34`）。`unprefixed: true`、`watch: {}`、`hooks: {}`。
- `shell` は含まれない。コメントは、呼び出し元のエージェントが持つサーバーの部分集合であることが必要で、`reviewer` が読み取り専用の約束を保つためだと説明する。
- `files_readonly` は `files.ts` と同じプログラムであり、書き込みを止めているのはプログラム内の `--mode readonly` だと明記している。

### `.github/atomaton/delegates/delegate_readonly_large/agent.md`

- 読み取り専用の委譲先で、`delegate_readonly` と同じ読み取りを、リクエスト上限のないモデルで行う。frontmatter は `name: delegate_readonly_large`、`knows_about: []`、`mcp_servers` は `files_readonly` の1つ。
- 本文は `delegate_readonly/agent.md` とほぼ同じで、違いは無料枠に関する段落が「上限のないモデル」の段落に置き換わっていること（有料であり、無料枠が拒否した後に呼ぶべきだと書く）、作業手順の見出しが同じであることなど。
- `description` は「`delegate_readonly` と同じ読み取り、上限のないモデルで」であり、書き込みの手段は持たない。

### `.github/atomaton/delegates/delegate_readonly_large/tools.yaml`

- `delegate_readonly/tools.yaml` と内容が同一である（`diff` の終了コード 0 で確認）。`files_readonly` を `--mode readonly` で1つ起動するだけで、`shell` は持たない。
- 違いはない。コメントも同一で、`unprefixed` の理由（ツール名を `read` のまま提示するため）と、読み取り専用が `files.ts` のモードで強制されることを説明している。
- `watch: {}`、`hooks: {}` も同じ。

### `.github/atomaton/delegates/delegates.yaml`

- どのサーバーがどの delegate フォルダをツールとして提示するかを定める名簿で、`delegate` サーバーは `delegate` と `delegate_large`、`delegate_readonly` サーバーは `delegate_readonly` と `delegate_readonly_large` を提示する（`delegates.yaml:36-41`）。
- 各フォルダには `agent.md` と `tools.yaml` の両方が必要で、`agent.md` の `mcp_servers` と `tools.yaml` の `servers` は同じ名前でなければならない。名簿にないフォルダは無視される、とコメントが説明する。
- モデルの設定は各 `agent.md` のフロントマターではなく `models.yaml` が主な場所だとコメントは述べる。ただし、ファイル本体は OrcaRouter が既定である旨を記し、フロントマターの `provider`・`model` の指定の仕方についてはドキュメントを参照させている。
