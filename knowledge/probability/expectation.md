---
schema_version: "1.0"
id: "prob.expectation"
title: "期待値"
title_en: "Expected value"
aliases: []
type: "concept"
domains: ["probability"]
knowledge_status: "established"
editorial_status: "draft"
created: "2026-12-06"
last_updated: "2026-12-06"
last_verified: null
prerequisites: ["prob.probability-distribution"]
relations: [{"target":"ml.mean-squared-error","type":"related_to"},{"target":"ml.loss-function","type":"related_to"}]
sources: ["blitzstein"]
verification: {"mathematical":{"status":"pending"},"computational":{"status":"pending"},"source_check":{"status":"pending"},"editorial_review":{"status":"pending"}}
review_interval_days: 730
---
# 期待値

## 30秒で思い出す

確率分布に基づく重み付き平均。

## 定義・成立条件・数学的性質

可積分な実数値確率変数について $\mathbb E[X]=\int x\,dP_X(x)$。離散型なら $\sum_x xP(X=x)$、密度 $f$ を持つなら $\int xf(x)\,dx$。可積分性は $\mathbb E[|X|]<\infty$ を意味する。

## 具体例

公正な六面サイコロの目の期待値は $(1+2+3+4+5+6)/6=3.5$。

## 誤解・適用限界

期待値は実現可能な値とは限らない。Cauchy分布には通常の期待値が存在しない。

## 出典

参照候補: `blitzstein`（出典台帳参照。主張との独立照合は未完了）。
