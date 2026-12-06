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
relations: [{"target":"stat.maximum-likelihood-estimation","type":"related_to"},{"target":"stat.maximum-likelihood-estimation","type":"equivalent_under","condition":"独立な平均0・共通の固定正分散の正規誤差回帰、同じ平均パラメータ候補範囲、解が存在する場合の最適解集合"}]
sources: ["sklearn-metrics","wisconsin-mse","stanford-normal"]
verification: {"mathematical":{"status":"pass","evidence":"AIによる導出・外部資料照合。予測MSEと推定量MSE、交差項がゼロになることによる分解、正規モデルの負対数尤度が定数＋SSE/(2σ²)。 詳細: architecture/phase01-academic-review.md","checked_on":"2026-12-06"},"computational":{"status":"pending"},"source_check":{"status":"pending"},"editorial_review":{"status":"pending"}}
review_interval_days: 730
---
# 平均二乗誤差

## 30秒で思い出す

実測値と予測値の差を一つずつ二乗して平均する指標。大きな予測ミスほど強く反映される。

## 定義・成立条件・数学的性質

$n>0$ 個の予測について、

$$
\mathrm{MSE}=\frac1n\sum_{i=1}^n(y_i-\hat y_i)^2
$$

$y_i$ は $i$ 番目の実測値、$\hat y_i$ は対応する予測値。$\sum$ は足し合わせる記号である。

統計学では、データによって変動する推定量（推定値を計算する規則） $\hat\theta$ と真の値 $\theta$ の差の二乗の期待値 $\mathbb E[(\hat\theta-\theta)^2]$ もMSEと呼ぶ。有限二次モーメント（推定値の二乗の期待値が有限）の下で、分散（ばらつき）とバイアス（推定値の期待値と真の値の差）の二乗の和になる。各観測の誤差が独立で平均0、共通の固定分散 $\sigma^2>0$ の正規分布に従う回帰モデルでは、負の対数尤度は平均パラメータに依存しない定数と $n\,\mathrm{MSE}/(2\sigma^2)$ の和になる。そのため、同じ候補範囲でのMSE最小化と最尤推定は同じ最適解の集合を持つ（解が存在する場合）。

## 具体例

| データ | 実測値 | 予測値 | 差 | 差の二乗 |
| --- | ---: | ---: | ---: | ---: |
| 1 | 1 | 2 | -1 | 1 |
| 2 | 3 | 5 | -2 | 4 |

差を二乗し、2個のデータで平均する。

$$
\mathrm{MSE}=\frac{(1-2)^2+(3-5)^2}{2}
=\frac{1+4}{2}=2.5
$$

## 誤解・適用限界

MSEの単位は実測値の単位の二乗になる。極端な値（外れ値）の影響を受けやすい。また、学習に使ったデータだけでMSEを計算しても、新しいデータでの予測性能（汎化性能）をそれだけで保証することはできない。

## 出典

照合した外部資料: `sklearn-metrics`、`wisconsin-mse`、`stanford-normal`。出典台帳および学術検証記録を参照。AIによる照合済み、独立レビューは未完了。
