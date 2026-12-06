---
schema_version: "1.0"
id: "stat.likelihood"
title: "尤度"
title_en: "Likelihood"
aliases: []
type: "concept"
domains: ["statistics","machine-learning"]
knowledge_status: "established"
editorial_status: "draft"
created: "2026-12-06"
last_updated: "2026-12-06"
last_verified: null
prerequisites: ["prob.probability-distribution"]
relations: [{"target":"stat.maximum-likelihood-estimation","type":"related_to"},{"target":"ml.log-loss","type":"related_to"}]
sources: ["berkeley-mle","cuny-prob"]
verification: {"mathematical":{"status":"pass","evidence":"AIによる導出・外部資料照合。固定観測に対する同時質量・密度、独立同分布の積、Bernoulliと二項の定数倍。 詳細: architecture/phase01-academic-review.md","checked_on":"2026-12-06"},"computational":{"status":"pending"},"source_check":{"status":"pending"},"editorial_review":{"status":"pending"}}
review_interval_days: 730
---
# 尤度

## 30秒で思い出す

実際に得られたデータが、ある仮定のもとでどれくらい生じやすいかを比較するための量。例えば硬貨の表の出やすさを推定する際に使う。

## 定義・成立条件・数学的性質

モデル（データの生じ方を表す数学的な仕組み）の性質を決める数値をパラメータ $\theta$ と呼ぶ。観測データ $x$ を固定し、全候補で共通の基準（離散型なら数え上げ、連続型なら通常は長さや体積）に対する同時確率質量または同時密度 $p_\theta(x)$ を $\theta$ の関数として見たものが尤度である。

$$
L(\theta;x)=p_\theta(x)
$$

各観測が互いに独立し、同じ分布に従うなら $L(\theta;x)=\prod_i p_\theta(x_i)$。$\prod$ は各項を掛け合わせる記号。

## 具体例

表の確率が $p$ の硬貨を独立に3回投げ、表・表・裏が出たとする。

$$
L(p)=p\times p\times(1-p)
$$

| 仮定した表の確率 | 尤度の計算 |
| --- | --- |
| 0.5 | $0.5\times0.5\times0.5=0.125$ |
| 0.7 | $0.7\times0.7\times0.3=0.147$ |

この2候補なら0.7の方がデータを説明する尤度が高い。表の回数だけを観測した場合は係数3が付くが、尤度を最大にする $p$ は同じである。

## 誤解・適用限界

尤度は「パラメータが正しい確率」ではない。密度を持つ連続データでは、点の確率ではなく密度を扱う。密度の尤度は1を超えることもある。独立性がなければ単純に各観測の確率を掛け合わせられない。

## 出典

照合した外部資料: `berkeley-mle`、`cuny-prob`。出典台帳および学術検証記録を参照。AIによる照合済み、独立レビューは未完了。
