# Phase 01 学術・数学検証記録（2026-12-06）

対象: 改訂版 d113b75fec896a809afdc653edf8762d435ebe25 の8 KU。外部文献との照合とAIによる数学的再導出を実施。これは人間による独立査読ではない。原候補教科書3冊の本文は未照合のため台帳では pending のまま、KUの参照は実際に閲覧した公開資料に置換した。資料の参照範囲は台帳に記載。全KUの editorial_status=draft、source_check/editorial_review=pending、last_verified=null を維持する。mathematical=pass はこの記録で明示した数学的確認に限定する。

| KU | 外部根拠・確認範囲 | 数学的再確認と変更 |
|---|---|---|
| 確率変数 | cuny-prob, uw-prob: measurable function, Borel event | 定義通り逆像が事象。独立公正2硬貨の4結果のうち2つが X=1、P=1/2。 |
| 確率分布 | cuny-prob, uw-prob: induced measure, CDF, density, Bernoulli | 半直線上の値が一致する確率測度はBorel集合全体で一致する（測度の一意性）。Borel集合に限定、絶対連続型を補足。0.3+0.7=1。 |
| 期待値 | cuny-prob, uw-prob: expectation, dice; nist-cauchy: undefined mean | 有限の期待値は絶対可積分。Cauchyでは正側の積分が log(1+R²)/(2π) と発散し負側も同様。離散の場合の説明に限定し無限大と未定義を区別。 |
| 尤度 | berkeley-mle: likelihood, IID Bernoulli; cuny-prob: common measure/densities | 順序付き Bernoulli データの p²(1-p) は p=0.5で0.125、0.7で0.147。成功回数だけの尤度は3倍でargmax不変。密度は1超も可。 |
| 最尤推定 | berkeley-mle: definition, derivative and Bernoulli | logは単調増加。0<k<nで二階微分 -k/p²-(n-k)/(1-p)²<0、唯一解k/n。閉区間[0,1]の端点も確認。開区間なら全成功/全失敗で最大値なし。一般の停留点は最大とは限らない。 |
| 損失関数 | mit-risk: loss, expected and empirical risk | 経験リスクは観測損失の平均、期待リスクは分布に関する期待値。二乗損失1、4を再計算。意思決定への適用も明示。 |
| 平均二乗誤差 | sklearn-metrics §3.4.6.3; wisconsin-mse: bias-variance; stanford-normal: coefficients | ((1-2)²+(3-5)²)/2=2.5。固定真値θに対し E[(T-θ)²]=Var(T)+(E[T]-θ)²（交差項はE[T-E[T]]=0）。独立N(0,σ²)誤差・固定正分散のとき負対数尤度 n/2 log(2πσ²)+SSE/(2σ²)、SSE=n MSE。同一候補集合・解の存在を条件とし、関係メタデータも修正。 |
| 対数損失 | sklearn-metrics §3.4.4.12; berkeley-mle: Bernoulli likelihood | 条件付き独立なら L=∏q_i(y_i)、-log L=Σ[-log q_i(y_i)]。固定n>0の平均化でargmin不変。qは正規化されたクラス確率。正解確率0の損失は+∞（極限）、クリップは別処理。2件例は0.916290731874…、近似記号を修正。 |

## 検証の境界

外部資料は公開HTMLの関連箇所を閲覧し、主要な定義・式を照合した。出典候補の教科書全文・個別ページの独立査読はしていない。引用元の記述だけで証明済みとは扱わず、上記のように条件や計算を確認した。公開基準は緩和しない。ブラウザ確認については利用者が改訂版を閲覧し問題ないと報告した（2026-12-06）。個別の検索語・画面幅・端末のテスト記録は未取得。今回の学術修正後の表示は再確認対象。

自動計算テストの結果は当該コミットのCIを参照。人間による最終レビュー・公開承認は別途必要。