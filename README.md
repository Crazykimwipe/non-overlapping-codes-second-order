# A positive logarithmic correction for non-overlapping codes

[Paper (PDF)](second-order.pdf) · [Version DOI](https://doi.org/10.5281/zenodo.24690069) · [日本語](README.ja.md) · [Earlier results](prior-work.md)

## Companion papers

- [All-length construction](https://github.com/Crazykimwipe/non-overlapping-codes) · [Version DOI](https://doi.org/10.5281/zenodo.24690063). Constructs non-overlapping codes that attain the sharp leading constant at every sufficiently large word length.
- [Exact alphabet threshold](https://github.com/Crazykimwipe/non-overlapping-code-thresholds) · [Version DOI](https://doi.org/10.5281/zenodo.24690071). Determines the least alphabet size beyond which the elementary split construction is optimal at each fixed word length.

## Overview

For a fixed alphabet of size $q\ge2$, let $S_n(q)$ be the maximum number of length-$n$ words with no proper nonempty prefix equal to a suffix, including within one word. The leading constant for $nS_n(q)/q^n$ is $a/e$, where $a=1-1/q$. We give an explicit family with

$$
\frac{n|C_n|}{q^n}=\frac{a}{e}\left(1+\frac{\log_q n}{n}\right)+O_q(1/n).
$$

In particular, the normalized maximum exceeds its limiting value at **every sufficiently large length**. Different short markers can terminate after different numbers of zeros. Reading digits of a single base-$q$ integer selects them with accuracy $O_q(n^{-2})$ in their total probability. An inclusion–exclusion expansion gives the displayed correction and a more precise, computable finite-length estimate. The coefficient for the optimum itself remains open.

The result also restricts when the classical Gilbert–Levenshtein family can be maximum. Among the first $N$ lengths, at most $O_q(\sqrt N)$ can have this property. In the binary case each such large $n$ lies within $O(\sqrt n)$ of a power of two. Blackburn raised the possibility of infinitely many optimal lengths for the classical family, and the sparsity bound allows this possibility. [Blackburn's question](https://arxiv.org/html/2611.21913v2#S1) · [All-length leading constant](https://doi.org/10.5281/zenodo.24688725)

## Reproduce the counts

Python 3.10 or newer, standard library only.

```sh
python second_order.py --self-test
python second_order.py 2 1448
python second_order.py 2 5792
```

The self-test compares 158 small code families word by word, then checks six exact counts against a separate suffix automaton. At $n=1448$ the binary normalized size is $0.184894522325$, above $1/(2e)=0.183939720586\ldots$. A rational lower bound for $e$ certifies the displayed direction of the inequality independently of decimal rounding.

This is a research preprint by Naoki Yoshida, an independent researcher publishing under the GitHub handle Crazykimwipe. The paper acknowledges OpenAI Codex's role in the proofs, programs and manuscript.
