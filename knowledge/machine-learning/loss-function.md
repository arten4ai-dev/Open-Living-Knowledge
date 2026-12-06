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

予測がどれくらい外れているかを数値化する規則。一般に小さいほど望ましい予測とみなす。

## 定義・成立条件・数学的性質

実測値を $y$、予測値を $\hat y$ とし、損失を $\ell(y,\hat y)$ と書く。$n$ 個のデータの平均損失

$
\frac1n\sum_{i=1}^n\ell(y_i,\hat y_i)
$

は経験リスク（手元のデータに基づく平均的な損失）の一例である。データが生じる分布全体での平均損失（期待リスク）とは区別する。

## 具体例

二乗誤差 $(y-\hat y)^2$ を損失として使う。実測値が2のとき、

| 予測値 | 損失の計算 |
| ---: | --- |
| 3 | $(2-3)^2=1$ |
| 4 | $(2-4)^2=4$ |

この規則では予測3の方が損失が小さい。

## 誤解・適用限界

目的によって適切な損失は異なる。例えば過大予測と過小予測で被害が違えば、その違いを考慮する必要がある。学習に使う損失と最終的な評価指標が同じである必要もない。

## 出典

参照候補: `isl`（出典台帳参照。主張との独立照合は未完了）。
