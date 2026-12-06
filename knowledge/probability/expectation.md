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
sources: ["cuny-prob","uw-prob","nist-cauchy"]
verification: {"mathematical":{"status":"pass","evidence":"AIによる導出・外部資料照合。分布に関する積分、可積分性、離散和と密度積分。Cauchyの正負部分は各々発散。 詳細: architecture/phase01-academic-review.md","checked_on":"2026-12-06"},"computational":{"status":"pending"},"source_check":{"status":"pending"},"editorial_review":{"status":"pending"}}
review_interval_days: 730
---
# 期待値

## 30秒で思い出す

偶然に決まる値の、出やすさを考慮した平均。離散的な値なら、値にその確率を掛けて足し合わせる。

## 定義・成立条件・数学的性質

確率変数 $X$ の絶対値の平均が有限（$\mathbb E[|X|]<\infty$、可積分という）なら、期待値は

$$
\mathbb E[X]=\int x\,dP_X(x)
$$

で定義される。離散型なら $\sum_x xP(X=x)$、確率密度 $f$ を持つ場合は $\int xf(x)\,dx$ となる。$\sum$ は各項を足し合わせる記号。

## 具体例

公正な六面サイコロでは各目の確率が $1/6$ なので、

$$
\mathbb E[X]=1\times\frac16+2\times\frac16+3\times\frac16+4\times\frac16+5\times\frac16+6\times\frac16=\frac{21}{6}=3.5
$$

## 誤解・適用限界

期待値は実際に出る値とは限らない（サイコロで3.5は出ない）。期待値が無限大になる場合や、定義できない場合もある。例えばCauchy分布は正の部分と負の部分の積分がともに発散するため、期待値が定義できない。

## 出典

照合した外部資料: `cuny-prob`、`uw-prob`、`nist-cauchy`。出典台帳および学術検証記録を参照。AIによる照合済み、独立レビューは未完了。
