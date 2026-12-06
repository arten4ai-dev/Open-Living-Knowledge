---
schema_version: "1.0"
id: "ml.log-loss"
title: "対数損失"
title_en: "Log loss"
aliases: []
type: "metric"
domains: ["machine-learning","statistics","evaluation"]
knowledge_status: "established"
editorial_status: "draft"
created: "2026-12-06"
last_updated: "2026-12-06"
last_verified: null
prerequisites: ["ml.loss-function","stat.likelihood"]
relations: [{"target":"stat.maximum-likelihood-estimation","type":"related_to"}]
sources: ["isl"]
verification: {"mathematical":{"status":"pending"},"computational":{"status":"pending"},"source_check":{"status":"pending"},"editorial_review":{"status":"pending"}}
review_interval_days: 730
---
# 対数損失

## 30秒で思い出す

分類問題で、実際に正しかった選択肢にどれくらい高い確率を与えたかを評価する指標。正解に低い確率を与えると損失が大きくなる。

## 定義・成立条件・数学的性質

実際の分類先（クラス）を $y$、そのクラスに予測した確率を $q_y$ とすると、1件の対数損失は

$
\ell(y,q)=-\log q_y
$

ここで $\log$ は自然対数。2種類のクラスを0と1で表し、クラス1の予測確率を $p$ とすると、

$
\ell(y,p)=-y\log p-(1-y)\log(1-p)
$

となる（$0<p<1$）。独立な観測の条件付きクラス確率モデルでは、平均対数損失の最小化は条件付き最尤推定に対応する。

## 具体例

| データ | 実際のクラス $y$ | クラス1の予測確率 $p$ | 正解に与えた確率 |
| --- | ---: | ---: | ---: |
| 1 | 1 | 0.8 | 0.8 |
| 2 | 0 | 0.8 | $1-0.8=0.2$ |

2件の平均対数損失は、

$
\frac{-\log(0.8)-\log(1-0.8)}{2}
\approx\frac{0.2231+1.6094}{2}=0.9163
$

同じ予測確率でも、正解が異なれば損失は異なる。

## 誤解・適用限界

正解に確率0を与えたとき、数学的な損失は無限大。計算時に確率を微小な正の値に置き換える処理（クリップ）は、数学的定義とは別の実装上の選択である。

## 出典

参照候補: `isl`（出典台帳参照。主張との独立照合は未完了）。
