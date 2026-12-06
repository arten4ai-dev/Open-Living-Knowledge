---
schema_version: "1.0"
id: "ml.mean-squared-error"
title: "平均二乗誤差"
title_en: "Mean squared error"
aliases: ["MSE"]
type: "metric"
domains: ["machine-learning","statistics","evaluation"]
knowledge_status: "established"
editorial_status: "draft"
created: "2026-12-06"
last_updated: "2026-12-06"
last_verified: null
prerequisites: ["ml.loss-function","prob.expectation"]
relations: [{"target":"stat.maximum-likelihood-estimation","type":"related_to"},{"target":"stat.maximum-likelihood-estimation","type":"equivalent_under","condition":"独立・等分散の正規誤差回帰で平均パラメータを推定する場合の最適解"}]
sources: ["isl"]
verification: {"mathematical":{"status":"pending"},"computational":{"status":"pending"},"source_check":{"status":"pending"},"editorial_review":{"status":"pending"}}
review_interval_days: 730
---
# 平均二乗誤差

## 30秒で思い出す

誤差を二乗して平均する。大きな誤差を強く罰する。

## 定義・成立条件・数学的性質

標本MSEは $\frac1n\sum_{i=1}^n(y_i-\hat y_i)^2$（$n>0$）。推定量のMSEは $\mathbb E[(\hat\theta-\theta)^2]$。有限二次モーメントの下では分散とバイアスの二乗の和になる。独立・等分散の正規誤差回帰で平均パラメータを推定する場合、MSE最小化は最尤推定と等価。

## 具体例

観測 [1, 3]、予測 [2, 5] のMSEは $(1+4)/2=2.5$。

## 誤解・適用限界

単位は目的変数の二乗。外れ値に敏感。学習データのMSEだけでは汎化を評価できない。

## 出典

参照候補: `isl`（出典台帳参照。主張との独立照合は未完了）。
