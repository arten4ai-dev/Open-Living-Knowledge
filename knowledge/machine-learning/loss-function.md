---
schema_version: "1.0"
id: "ml.loss-function"
title: "損失関数"
title_en: "Loss function"
aliases: []
type: "concept"
domains: ["machine-learning","statistics"]
knowledge_status: "established"
editorial_status: "draft"
created: "2026-12-06"
last_updated: "2026-12-06"
last_verified: null
prerequisites: ["prob.expectation"]
relations: [{"target":"ml.mean-squared-error","type":"related_to"},{"target":"ml.log-loss","type":"related_to"}]
sources: ["isl"]
verification: {"mathematical":{"status":"pending"},"computational":{"status":"pending"},"source_check":{"status":"pending"},"editorial_review":{"status":"pending"}}
review_interval_days: 730
---
# 損失関数

## 30秒で思い出す

予測や意思決定の誤りに数値的な費用を割り当てる関数。

## 定義・成立条件・数学的性質

予測 $\hat y$ と観測 $y$ に対する損失 $\ell(y,\hat y)$ を定める。標本平均 $\frac1n\sum_i\ell(y_i,\hat y_i)$ は経験リスクの一例。母集団での期待損失とは区別する。

## 具体例

観測値2に予測3を与えると、二乗誤差は1。予測4なら4。

## 誤解・適用限界

損失と評価指標は目的により異なる。非対称な費用や分布の違いを無視しない。

## 出典

参照候補: `isl`（出典台帳参照。主張との独立照合は未完了）。
