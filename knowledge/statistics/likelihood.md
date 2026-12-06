---
schema_version: "1.0"
id: "stat.likelihood"
title: "尤度"
title_en: "Likelihood"
aliases: []
type: "concept"
domains: ["statistics","machine-learning"]
knowledge_status: "established"
editorial_status: "draft"
created: "2026-12-06"
last_updated: "2026-12-06"
last_verified: null
prerequisites: ["prob.probability-distribution"]
relations: [{"target":"stat.maximum-likelihood-estimation","type":"related_to"},{"target":"ml.log-loss","type":"related_to"}]
sources: ["wasserman"]
verification: {"mathematical":{"status":"pending"},"computational":{"status":"pending"},"source_check":{"status":"pending"},"editorial_review":{"status":"pending"}}
review_interval_days: 730
---
# 尤度

## 30秒で思い出す

実際に得られたデータが、ある仮定のもとでどれくらい生じやすいかを比較するための量。例えば硬貨の表の出やすさを推定する際に使う。

## 定義・成立条件・数学的性質

モデル（データの生じ方を表す数学的な仕組み）の性質を決める数値をパラメータ $\theta$ と呼ぶ。観測データ $x$ を固定し、共通の基準測度に対する確率質量または同時密度 $p_\theta(x)$ を $\theta$ の関数として見たものが尤度である。

$
L(\theta;x)=p_\theta(x)
$

各観測が互いに独立し、同じ分布に従うなら $L(\theta;x)=\prod_i p_\theta(x_i)$。$\prod$ は各項を掛け合わせる記号。

## 具体例

表の確率が $p$ の硬貨を独立に3回投げ、表・表・裏が出たとする。

$
L(p)=p\times p\times(1-p)
$

| 仮定した表の確率 | 尤度の計算 |
| --- | --- |
| 0.5 | $0.5\times0.5\times0.5=0.125$ |
| 0.7 | $0.7\times0.7\times0.3=0.147$ |

この2候補なら0.7の方がデータを説明する尤度が高い。表の回数だけを観測した場合は係数3が付くが、尤度を最大にする $p$ は同じである。

## 誤解・適用限界

尤度は「パラメータが正しい確率」ではない。連続データでは通常、確率ではなく密度を扱う。独立性がなければ単純に各観測の確率を掛け合わせられない。

## 出典

参照候補: `wasserman`（出典台帳参照。主張との独立照合は未完了）。
