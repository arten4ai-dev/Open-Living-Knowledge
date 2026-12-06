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

観測されたクラスに割り当てた予測確率の負の対数。

## 定義・成立条件・数学的性質

クラス確率 $q_y$ に対して $\ell(y,q)=-\log q_y$。自然対数を用いる。二値分類では $-y\log p-(1-y)\log(1-p)$（$0<p<1$）。独立な条件付きクラスモデルでは平均対数損失の最小化が条件付き最尤推定に対応する。

## 具体例

真のクラスに0.8を割り当てれば損失は約0.2231、0.2なら約1.6094。

## 誤解・適用限界

真のクラスの確率が0なら損失は無限大。数値クリップは数学的定義とは別の実装上の選択。

## 出典

参照候補: `isl`（出典台帳参照。主張との独立照合は未完了）。
