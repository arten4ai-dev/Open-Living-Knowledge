# 基本設計 v0.1

## 正本と利用目的
Git上のMarkdown本文とYAML front matterを正本とする。HTML、分類索引、逆リンク、グラフ、検索用データは生成物。初期は静的サイト（Sphinx + MySTを候補）とし、DBや専用サーバーを前提としない。日本語本文・英語正式名称・略称を提供する。

## KU (Knowledge Unit)
独立して参照・検証・更新する価値のある知識単位。concept, theorem, method, algorithm, model, metric, comparison, guide, pitfall。分類は多値で、同じ知識の正本を複製しない。IDは英小文字の名前空間とslug（例 stat.likelihood）。移動・改名でもIDを維持する。廃止時は後継IDを記録し再利用しない。

## 本文
要約（30秒）、定義・目的、前提、数学的定式化、仮定と成立条件、導出・証明（該当時）、具体例、実装（該当時）、誤解・適用限界、関連、出典。該当しない項目は理由を明示できる。ページ長を強制しない。仮定の違いによる定義の差を明記する。

## 関係と分類
 taxonomy.yaml と relation-types.yaml を使用。前提関係は有向非巡回を目標とし、循環は設計上の問題として検討する。対称関係の逆向きは自動生成。equivalent_under には条件と何が等価かを記述。関係は同一KU間の自己参照を禁止する。

## 状態
knowledge_status は established, conditional, contested, emerging。これは編集状態とは別軸。editorial_status は draft, reviewed, published。出典・数学・計算・編集の検証状態は独立したフィールドで管理する。published は公開基準の通過と人間承認を意味する。単なるmainへの配置を公開認定としない。

## 日付
created, last_updated, last_verified を分離。未確認はnull。確認日は根拠と記録がある場合にのみ更新する。レビュー周期は governance/update-policy.md。スキーマは schemas/knowledge-unit.schema.json。

## 技術方針
Python、NumPy/SciPy、SymPy、pytest、JSON Schemaを候補とし、Phase 01で依存バージョンを固定して動作を検証する。GitHub Actionsで品質検査、GitHub Pagesで公開する予定。現時点で実行基盤の採用・動作確認は未完了。
