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
sources: ["cuny-prob","uw-prob"]
verification: {"mathematical":{"status":"pass","evidence":"AIによる導出・外部資料照合。押し出し測度、CDFの一意性（半直線がBorel集合族を生成し確率測度を一意に定める）、密度による区間確率。 詳細: architecture/phase01-academic-review.md","checked_on":"2026-12-06"},"computational":{"status":"pending"},"source_check":{"status":"pending"},"editorial_review":{"status":"pending"}}
review_interval_days: 730
---
# 確率分布

## 30秒で思い出す

どの値がどれくらいの確率で現れるかを表したもの。サイコロなら、各目の出やすさに相当する。

## 定義・成立条件・数学的性質

確率変数 $X$ の分布は、値がBorel集合 $B$（区間などから生成される集合）に入る確率 $P_X(B)=P(X\in B)$ で表す。実数値の場合、累積分布関数 $F(x)=P(X\le x)$（値が $x$ 以下となる確率）で分布が一意に定まる。

離散型（数え上げられる値を取る型）では各値の確率を用いる。絶対連続型（実数上の長さに対する密度を持つ型）では確率密度 $f$ を用い、区間の確率は $\int_a^b f(x)\,dx$ で求める。

## 具体例

表が出る確率が0.3の硬貨を1回投げ、表を1、裏を0とする（ベルヌーイ分布）。

| 値 $X$ | 確率 |
| --- | ---: |
| 0（裏） | 0.7 |
| 1（表） | 0.3 |

全体の確率は $0.7+0.3=1$。例えば $F(0)=P(X\le 0)=0.7$ である。

## 誤解・適用限界

確率密度の高さそのものは確率ではない。区間にわたって積分する必要がある。すべての分布が確率密度を持つわけでもない。

## 出典

照合した外部資料: `cuny-prob`、`uw-prob`。出典台帳および学術検証記録を参照。AIによる照合済み、独立レビューは未完了。
