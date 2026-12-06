---
schema_version: "1.0"
id: "stat.maximum-likelihood-estimation"
title: "最尤推定"
title_en: "Maximum likelihood estimation"
aliases: ["MLE","最尤法"]
type: "method"
domains: ["statistics","machine-learning"]
knowledge_status: "established"
editorial_status: "draft"
created: "2026-12-06"
last_updated: "2026-12-06"
last_verified: null
prerequisites: ["stat.likelihood"]
relations: [{"target":"ml.log-loss","type":"related_to"},{"target":"ml.mean-squared-error","type":"related_to"}]
sources: ["wasserman"]
verification: {"mathematical":{"status":"pending"},"computational":{"status":"pending"},"source_check":{"status":"pending"},"editorial_review":{"status":"pending"}}
review_interval_days: 730
---
# 最尤推定

## 30秒で思い出す

実際のデータを最も生じやすくするモデルの設定値を選ぶ方法。硬貨の表の出やすさなど、未知の値を推定するのに使う。

## 定義・成立条件・数学的性質

モデルの設定値をパラメータ $\theta$、その候補全体を $\Theta$、観測データを $x$ とする。尤度 $L(\theta;x)$ が最大になる候補を選ぶ。

$
\hat\theta\in\arg\max_{\theta\in\Theta}L(\theta;x)
$

$\arg\max$ は最大値を与える引数（ここでは設定値）の集合。最大値が正で存在する場合、対数を取っても最大化する位置は変わらない。微分可能な内点解では対数尤度の微分が0になる（スコア方程式）。

## 具体例

表の確率が未知の硬貨を独立に10回投げ、7回表が出たとする。ベルヌーイモデルでは、表の回数 $k$、試行回数 $n>0$ に対する最尤推定値は $\hat p=k/n$ である。

$
\hat p=\frac{7}{10}=0.7
$

実際、$0<k<n$ では対数尤度の微分 $k/p-(n-k)/(1-p)=0$ を解くと $\hat p=k/n$ となり、二階微分が負なので最大となる。$k=0,n$ の場合は端点で最大になる。

## 誤解・適用限界

どのモデルでも解が存在する、一つに決まる、平均的に真の値と一致する（不偏性）、という保証はない。大標本での正規分布への近づき方（漸近正規性）にも条件がある。

## 出典

参照候補: `wasserman`（出典台帳参照。主張との独立照合は未完了）。
