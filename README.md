# Sharp suppression of quantum revivals at fixed relative bandwidth

**Yaolong Shen · East China Normal University**

Proposed full solution to [Physics Commons PC-91633](https://github.com/OpenRSI-Foundation/physics-commons/issues/15977). For a spectral width at most three times the mean excitation energy, the optimal exponential decay rate of the worst late-time **probability** is
$$
 3\int_{1/3}^1 \sqrt{\frac{u^2-1/9}{1-u^2}}\,du
 =2.498348127732516\ldots .
$$
The proof gives the rate for all fixed width ratios above two.

## Reading and reproduction

* [Main proof](proof.md) states the result, transfers the problem between continuous time and a polynomial problem, and gives a convergent numerical certificate.
* [Lattice lemma](lattice.md) solves that polynomial problem. The same potential on two arcs gives the upper bound and, through positive-coefficient polynomials, the lower bound.
* [Work log](log.md) records the methods and checks.

From this directory with Python 3.10 or later run

```console
python -IBS rate.py
```

The [script](rate.py) uses only integer and rational arithmetic from the standard library. Compare with [the output](check_output.txt). The two decimal endpoints differ by $10^{-30}$. This checks the evaluation of the integral. The analytical proof needs mathematical review.

## Sources

* [Xiaotian Li's problem proposal, issue 15977](https://github.com/OpenRSI-Foundation/physics-commons/issues/15977), for the question, conventions and requested precision.
* [Yu-Hao Chen and Renata Wong, *Sharp energy limit on suppressing quantum revivals*](https://arxiv.org/abs/2612.33926), for the underlying question, known width bounds and the independent two-level factor enforcing orthogonality.
* [Walter Bergweiler and Alexandre Eremenko, *Distribution of zeros of polynomials with positive coefficients*, Theorem 1](https://www.math.purdue.edu/~eremenko/dvi/saddle13.pdf), for the realization of a conjugation-symmetric probability measure whose logarithmic potential is maximal on the positive radius at each modulus.

Developed with OpenAI GPT-6 via Codex and parallel research agents. Text and data are licensed under CC BY 4.0 and code under Apache-2.0.
