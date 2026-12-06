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

偶然に決まる値の、出やすさを考慮した平均。値にその確率を掛けて足し合わせる。

## 定義・成立条件・数学的性質

確率変数 $X$ の絶対値の平均が有限（$\mathbb E[|X|]<\infty$、可積分という）なら、期待値は

$
\mathbb E[X]=\int x\,dP_X(x)
$

で定義される。離散型なら $\sum_x xP(X=x)$、確率密度 $f$ を持つ場合は $\int xf(x)\,dx$ となる。$\sum$ は各項を足し合わせる記号。

## 具体例

公正な六面サイコロでは各目の確率が $1/6$ なので、

$
\mathbb E[X]=1\times\frac16+2\times\frac16+3\times\frac16+4\times\frac16+5\times\frac16+6\times\frac16=\frac{21}{6}=3.5
$

## 誤解・適用限界

期待値は実際に出る値とは限らない（サイコロで3.5は出ない）。平均が有限になるとは限らず、例えばCauchy分布には通常の期待値が存在しない。

## 出典

参照候補: `blitzstein`（出典台帳参照。主張との独立照合は未完了）。
