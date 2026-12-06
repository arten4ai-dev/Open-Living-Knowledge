---
schema_version: "1.0"
id: "ml.mean-squared-error"
title: "平均二乗誤差"
title_en: "Mean squared error"
aliases: ["MSE"]
type: "metric"
domains: ["machine-learning","statistics","evaluation"]
knowledge_status: "established"
editorial_status: "draft"
created: "2026-12-06"
last_updated: "2026-12-06"
last_verified: null
prerequisites: ["ml.loss-function","prob.expectation"]
relations: [{"target":"stat.maximum-likelihood-estimation","type":"related_to"},{"target":"stat.maximum-likelihood-estimation","type":"equivalent_under","condition":"独立・等分散の正規誤差回帰で平均パラメータを推定する場合の最適解"}]
sources: ["isl"]
verification: {"mathematical":{"status":"pending"},"computational":{"status":"pending"},"source_check":{"status":"pending"},"editorial_review":{"status":"pending"}}
review_interval_days: 730
---
# 平均二乗誤差

## 30秒で思い出す

実測値と予測値の差を一つずつ二乗して平均する指標。大きな予測ミスほど強く反映される。

## 定義・成立条件・数学的性質

$n>0$ 個の予測について、

$
\mathrm{MSE}=\frac1n\sum_{i=1}^n(y_i-\hat y_i)^2
$

$y_i$ は $i$ 番目の実測値、$\hat y_i$ は対応する予測値。$\sum$ は足し合わせる記号である。

統計学では、推定値 $\hat\theta$ と真の値 $\theta$ の差の二乗の期待値 $\mathbb E[(\hat\theta-\theta)^2]$ もMSEと呼ぶ。有限二次モーメント（推定値の二乗の期待値が有限）の下で、分散（ばらつき）とバイアス（推定値の期待値と真の値の差）の二乗の和になる。独立で共通の固定分散を持つ正規誤差回帰では、平均パラメータに関するMSE最小化と最尤推定は同じ最適解を与える。

## 具体例

| データ | 実測値 | 予測値 | 差 | 差の二乗 |
| --- | ---: | ---: | ---: | ---: |
| 1 | 1 | 2 | -1 | 1 |
| 2 | 3 | 5 | -2 | 4 |

差を二乗し、2個のデータで平均する。

$
\mathrm{MSE}=\frac{(1-2)^2+(3-5)^2}{2}
=\frac{1+4}{2}=2.5
$

## 誤解・適用限界

MSEの単位は実測値の単位の二乗になる。極端な値（外れ値）の影響を受けやすい。また、学習に使ったデータだけでMSEを計算しても、新しいデータでの予測性能（汎化性能）は分からない。

## 出典

参照候補: `isl`（出典台帳参照。主張との独立照合は未完了）。
