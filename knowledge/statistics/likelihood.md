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

観測データを固定し、モデルのパラメータの関数として確率質量または密度を扱う。

## 定義・成立条件・数学的性質

共通の基準測度に対する同時密度または質量 $p_\theta(x)$ が与えられるとき、$L(\theta;x)=p_\theta(x)$。独立同分布の観測では $L(\theta;x)=\prod_i p_\theta(x_i)$。

## 具体例

ベルヌーイ試行で順序付きデータ $(1,1,0)$ を観測すると $L(p)=p^2(1-p)$。成功回数だけを観測するモデルでは係数3が付くが、最大化する $p$ は同じ。

## 誤解・適用限界

尤度はパラメータ上の確率分布ではない。連続データでは密度を用いる。独立性なしに積へ分解しない。

## 出典

参照候補: `wasserman`（出典台帳参照。主張との独立照合は未完了）。
