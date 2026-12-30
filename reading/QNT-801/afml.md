# Advances in Financial Machine Learning: Assignment Sheets

`QNT-801` · Marcos López de Prado · Wiley, 2018 · [course reading page](README.md) · [test forms](afml.tests.md) · [answer key](afml.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Labels that overlap, sample uniqueness and purged k-fold

`QNT-801/afml/u01` · read: Chapter 3 (labelling, the triple-barrier method), Chapter 4 (sample weights, concurrency and uniqueness) and Chapter 7 (cross-validation in finance: purging and embargo) · 5 hours

The edition's own exercises: Exercises at the end of Chapters 3, 4 and 7; do the ones that ask for code on your own price series

**Before reading, attempt these two questions.**

1. Three labels use the day ranges 1 to 3, 3 to 5 and 4 to 5. Define the average uniqueness of a label and compute it for each of the three.
2. A triple-barrier label has a profit-taking barrier at +2 percent, a stop-loss at -1 percent and a vertical barrier after 5 days. Daily closes relative to entry are +0.5, +1.2, -1.3, +2.4 and +3.0 percent. Which barrier is touched first and what is the label?

**Worked example.** A series has $T = 1000$ daily observations, labels with horizon $h = 10$, 5 folds and an embargo of $e = 5$. Observations are indexed $0$ to $T-1$ and the label of observation $i$ uses the days $i$ to $i+h$. Folds are contiguous blocks in time order. A training observation is purged if its label days overlap the days used by any test label, and an embargo then removes the next $e$ training observations after the last day used by a test label. Ignore the fact that the last few labels run past the sample. For the third fold, list what is removed and give the size of the training set. Then give the total number of removed observations summed over all five folds.

1. Fold 3 tests observations 400 to 599; its labels use days 400 to 609.
2. Before the test block: observation $i$ overlaps if $i + 10 \ge 400$, so 390 to 399 are purged (10).
3. After the test block: observations 600 to 609 start inside the days used by test labels, so they are purged (10). The embargo removes 610 to 614 (5).
4. Training size: $1000 - 200 - 25 = 775$.
5. Fold 1 has nothing before it: $10 + 5 = 15$ removed. Folds 2, 3, 4: 25 each. Fold 5 has nothing after it: 10 removed. Total $15 + 75 + 10 = 100$.

Answer: Fold 3: purge 390 to 399 and 600 to 609, embargo 610 to 614, training size 775. Over all folds 100 observations are removed.

**Now you, with some steps given.** A series has $T = 600$ observations, labels with horizon $h = 5$, 3 folds and an embargo of $e = 6$. Observations are indexed $0$ to $T-1$ and the label of observation $i$ uses the days $i$ to $i+h$. Folds are contiguous blocks in time order. A training observation is purged if its label days overlap the days used by any test label, and an embargo then removes the next $e$ training observations after the last day used by a test label. Ignore the fact that the last few labels run past the sample. Give the training size of each fold and the total number of removed observations.

1. Fold 2 tests 200 to 399; its labels use days 200 to 404. Purged before: 195 to 199 (5). Purged after: 400 to 404 (5). Embargo: 405 to 410 (6). Training size $600 - 200 - 16 = 384$.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why ordinary k-fold cross-validation leaks in finance and how purging and an embargo repair it.

Sit it: `make sit UNIT=QNT-801/afml/u01`

<a id="u02"></a>

## u02: Backtest overfitting, combinatorial purged cross-validation and the deflated Sharpe ratio

`QNT-801/afml/u02` · read: Chapter 11 (the dangers of backtesting), Chapter 12 (backtesting through cross-validation, combinatorial purged cross-validation) and Chapter 14 (backtest statistics: probabilistic and deflated Sharpe ratio) · 5 hours

The edition's own exercises: Exercises at the end of Chapters 11, 12 and 14

**Before reading, attempt these two questions.**

1. You try 100 strategy variants with no skill on the same history and report the best Sharpe ratio. Why is that number not an estimate of anything useful, and which quantity should it be compared with?
2. A walk-forward backtest produces one path through history. What does combinatorial purged cross-validation produce instead, and why does that matter for judging a strategy?

**Worked example.** A strategy has an estimated Sharpe ratio of $0.10$ per day over $T = 500$ days, with return skewness $-0.5$ and kurtosis $5$. Compute the probabilistic Sharpe ratio against a benchmark of zero, $PSR = \Phi\left((\hat{SR} - SR^*)\sqrt{T-1} / \sqrt{1 - \gamma_3 \hat{SR} + \frac{\gamma_4 - 1}{4}\hat{SR}^2}\right)$. A calculator with the standard normal distribution function is allowed.

1. Variance term: $1 - (-0.5)(0.10) + \frac{5-1}{4}(0.10)^2 = 1 + 0.05 + 0.01 = 1.06$.
2. Statistic: $0.10 \cdot \sqrt{499}/\sqrt{1.06} = 2.2338/1.0296 = 2.170$.
3. $\Phi(2.170) = 0.985$.

Answer: $PSR(0) = 0.985$.

**Now you, with some steps given.** The strategy of the worked example was the best of $N = 100$ trials whose daily Sharpe ratios have variance $V = 0.0025$. The expected maximum of unskilled trials is $SR_0 = \sqrt{V}\left((1-\gamma)\Phi^{-1}(1 - 1/N) + \gamma\Phi^{-1}(1 - 1/(Ne))\right)$ with $\gamma = 0.5772$; use $\Phi^{-1}(0.99) = 2.3263$ and $\Phi^{-1}(1 - 1/(100e)) = 2.6802$. Compute $SR_0$ and the deflated Sharpe ratio $PSR(SR_0)$. A calculator with the standard normal distribution function is allowed.

1. The variance term $1.06$ and $\sqrt{T-1} = 22.338$ are unchanged from the worked example.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain what the deflated Sharpe ratio corrects for and what you must record during research to be able to compute it.

Sit it: `make sit UNIT=QNT-801/afml/u02`
