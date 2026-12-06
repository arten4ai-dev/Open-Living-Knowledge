---
schema_version: "1.0"
id: "prob.probability-distribution"
title: "確率分布"
title_en: "Probability distribution"
aliases: []
type: "concept"
domains: ["probability"]
knowledge_status: "established"
editorial_status: "draft"
created: "2026-12-06"
last_updated: "2026-12-06"
last_verified: null
prerequisites: ["prob.random-variable"]
relations: [{"target":"prob.expectation","type":"related_to"},{"target":"stat.likelihood","type":"related_to"}]
sources: ["blitzstein"]
verification: {"mathematical":{"status":"pending"},"computational":{"status":"pending"},"source_check":{"status":"pending"},"editorial_review":{"status":"pending"}}
review_interval_days: 730
---
# 確率分布

## 30秒で思い出す

確率変数がどの範囲の値を取るかについての確率の割当て。

## 定義・成立条件・数学的性質

分布は $P_X(B)=P(X\in B)$。実数値の場合、累積分布関数 $F(x)=P(X\le x)$ で一意に定まる。離散型では確率質量、絶対連続型では密度を用いる。

## 具体例

表の確率が0.3のベルヌーイ変数では $P(X=1)=0.3$、$P(X=0)=0.7$。

## 誤解・適用限界

密度の値は点の確率ではない。すべての分布が密度を持つわけでもない。

## 出典

参照候補: `blitzstein`（出典台帳参照。主張との独立照合は未完了）。
