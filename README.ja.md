# 非重複符号の最大数は、極限にどちらから近づくか

[論文 PDF](second-order.pdf) · [この版の DOI](https://doi.org/10.5281/zenodo.24690069) · [English](README.md) · [先行研究](prior-work.md)

## 関連論文

- [全語長での漸近構成](https://github.com/Crazykimwipe/non-overlapping-codes/blob/main/README.ja.md) · [版別 DOI](https://doi.org/10.5281/zenodo.24690063). 十分大きいすべての語長で、最適な先頭定数を達成する非重複符号を構成します。
- [アルファベットの最小閾値](https://github.com/Crazykimwipe/non-overlapping-code-thresholds/blob/main/README.ja.md) · [版別 DOI](https://doi.org/10.5281/zenodo.24690071). 語長を固定したとき、単純な分割構成が常に最適になる最小の文字数を決定します。

## 概要

文字数 $q$ を固定し、長さ $n$ の非重複符号の最大語数を $S_n(q)$ と書きます。正規化した量 $nS_n(q)/q^n$ は $a/e$ に近づきます。ここで $a=1-1/q$ です。今回、**十分大きいすべての長さで最大値が極限値より上にある**ことを証明しました。

構成した符号そのものについては、極限からのずれが

$$
\frac{n|C_n|}{q^n}-\frac{a}{e}
=\frac{a}{e}\frac{\log_q n}{n}+O_q(1/n)
$$

と定まります。先頭の目印に異なる長さを許し、その選び方を $q$ 進数の桁で指定することで、末尾で禁じるパターンを少なく抑えます。最大値 $S_n(q)$ に対しては、この正の二次項が下限を与えます。

もう一つの帰結は、古典的な Gilbert–Levenshtein 構成が本当に最大となる符号長の個数です。$N$ 以下にそのような長さは高々 $O_q(\sqrt N)$ 個しかありません。二進なら、十分大きい該当長はすべて、ある 2 のべきから $O(\sqrt n)$ 以内に入ります。個数が無限かどうかは引き続き未解決です。[Blackburn が提起した問い](https://arxiv.org/html/2611.21913v2#S1)

```sh
python second_order.py --self-test
python second_order.py 2 1448
```

二進の長さ1,448で、今回の符号の正規化語数は **0.184894522325** です。極限値 $1/(2e)$ の **0.183939720586…** を超えることを有理数でも確認できます。数え上げは Python の標準ライブラリで再現できます。
