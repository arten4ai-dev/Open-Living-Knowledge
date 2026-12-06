---
schema_version: "1.0"
id: "prob.random-variable"
title: "確率変数"
title_en: "Random variable"
aliases: []
type: "concept"
domains: ["probability"]
knowledge_status: "established"
editorial_status: "draft"
created: "2026-12-06"
last_updated: "2026-12-06"
last_verified: null
prerequisites: []
relations: [{"target":"prob.probability-distribution","type":"related_to"}]
sources: ["cuny-prob","uw-prob"]
verification: {"mathematical":{"status":"pass","evidence":"AIによる導出・外部資料照合。Borel可測性と逆像の定義。硬貨の4等確率結果から計算。 詳細: architecture/phase01-academic-review.md","checked_on":"2026-12-06"},"computational":{"status":"pending"},"source_check":{"status":"pending"},"editorial_review":{"status":"pending"}}
review_interval_days: 730
---
# 確率変数

## 30秒で思い出す

偶然に決まる結果を、計算できる数値に置き換えたもの。例えば硬貨の表を1、裏を0と表す。

## 定義・成立条件・数学的性質

結果の集合を $\Omega$、確率を割り当てられる事象の集まりを $\mathcal F$、確率を $P$ とする。この組を確率空間 $(\Omega,\mathcal F,P)$ という。

実数値確率変数は Borel 可測な関数 $X:\Omega\to\mathbb R$ である。ここで可測とは、値がある範囲に入るという事象に確率を割り当てられるようにする数学的条件である。厳密には任意のBorel集合（区間などから生成される集合）$B$ に対して $X^{-1}(B)\in\mathcal F$ が成立する。

## 具体例

公正な硬貨を独立に2回投げ、表の回数を $X$ とする。

| 試行結果 | 表の回数 $X$ |
| --- | ---: |
| 裏・裏 | 0 |
| 表・裏 | 1 |
| 裏・表 | 1 |
| 表・表 | 2 |

各試行結果の確率は $1/4$ なので、$P(X=1)=1/4+1/4=1/2$ となる。

## 誤解・適用限界

試行結果と、それを数値に変換する規則は別物である。同じ試行でも表の回数や最初の硬貨の結果など、異なる確率変数を定義できる。

## 出典

照合した外部資料: `cuny-prob`、`uw-prob`。出典台帳および学術検証記録を参照。AIによる照合済み、独立レビューは未完了。
