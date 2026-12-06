---
schema_version: "1.0"
id: "prob.random-variable"
title: "確率変数"
title_en: "Random variable"
aliases: []
type: "concept"
domains: ["probability"]
knowledge_status: "established"
editorial_status: "draft"
created: "2026-12-06"
last_updated: "2026-12-06"
last_verified: null
prerequisites: []
relations: [{"target":"prob.probability-distribution","type":"related_to"}]
sources: ["blitzstein"]
verification: {"mathematical":{"status":"pending"},"computational":{"status":"pending"},"source_check":{"status":"pending"},"editorial_review":{"status":"pending"}}
review_interval_days: 730
---
# 確率変数

## 30秒で思い出す

確率変数は確率空間から実数への可測関数。結果そのものではなく、結果を数値に写す。

## 定義・成立条件・数学的性質

確率空間 $(\Omega,\mathcal F,P)$ 上で、$X:\Omega\to\mathbb R$ がBorel可測なら実数値確率変数という。可測性により $P(X\in B)$ が定義できる。

## 具体例

公正な硬貨を2回投げ、表の回数を $X$ とすると、値は0, 1, 2で確率はそれぞれ1/4, 1/2, 1/4。

## 誤解・適用限界

試行結果と確率変数を混同しない。同じ試行上でも異なる写像を定義できる。

## 出典

参照候補: `blitzstein`（出典台帳参照。主張との独立照合は未完了）。
