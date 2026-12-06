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

観測データの尤度を最大にするパラメータを選ぶ推定法。

## 定義・成立条件・数学的性質

$\hat\theta\in\arg\max_{\theta\in\Theta}L(\theta;x)$。最大値が存在し、正の尤度を取る点では対数尤度の最大化と等価。微分可能な内点解はスコア方程式を満たすが、それだけでは大域最大を保証しない。

## 具体例

ベルヌーイ独立同分布標本で成功 $k$ 回、試行 $n>0$ 回なら $\hat p=k/n$。$0<k<n$ では対数尤度の微分 $k/p-(n-k)/(1-p)=0$、端点は直接比較する。

## 誤解・適用限界

解の存在・一意性、不偏性、漸近正規性は自動ではない。モデルの仮定と正則条件を確認する。

## 出典

参照候補: `wasserman`（出典台帳参照。主張との独立照合は未完了）。
