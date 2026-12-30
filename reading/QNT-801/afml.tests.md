# Advances in Financial Machine Learning: Test Forms

`QNT-801` · [assignment sheets](afml.md) · [answer key](afml.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Labels that overlap, sample uniqueness and purged k-fold

`QNT-801/afml/u01`

**Form A**

- **a1.** A series has $T = 1500$ observations, labels with horizon $h = 20$, 6 folds and an embargo of $e = 15$. Observations are indexed $0$ to $T-1$ and the label of observation $i$ uses the days $i$ to $i+h$. Folds are contiguous blocks in time order. A training observation is purged if its label days overlap the days used by any test label, and an embargo then removes the next $e$ training observations after the last day used by a test label. Ignore the fact that the last few labels run past the sample. Give the index ranges removed for fold 3 and its training size, the training sizes of folds 1 and 6, and the total number of removed observations over all folds.
- **a2.** Four labels use the day ranges 1 to 3, 2 to 4, 3 to 6 and 6 to 7. Compute the concurrency on each day, the average uniqueness of each label and the mean over the four labels. What does a mean well below 1 imply for bootstrap sampling of these observations?

**Form B**

- **b1.** A series has $T = 1200$ observations, labels with horizon $h = 15$, 4 folds and an embargo of $e = 12$. Observations are indexed $0$ to $T-1$ and the label of observation $i$ uses the days $i$ to $i+h$. Folds are contiguous blocks in time order. A training observation is purged if its label days overlap the days used by any test label, and an embargo then removes the next $e$ training observations after the last day used by a test label. Ignore the fact that the last few labels run past the sample. Give the index ranges removed for fold 2 and its training size, the training sizes of folds 1 and 4, and the total number of removed observations over all folds.
- **b2.** Four labels use the day ranges 1 to 4, 2 to 3, 4 to 6 and 5 to 8. Compute the concurrency on each day, the average uniqueness of each label and the mean over the four labels. Which label should get the largest sample weight if weights follow uniqueness, and why is that sensible?

**Explain (both forms).** Explain why ordinary k-fold cross-validation leaks in finance and how purging and an embargo repair it.

## u02: Backtest overfitting, combinatorial purged cross-validation and the deflated Sharpe ratio

`QNT-801/afml/u02`

**Form A**

- **a1.** Combinatorial purged cross-validation splits the history into $N = 10$ groups and tests on $k = 2$ of them at a time. How many train and test splits are there, in how many splits does a given group serve as a test group, and how many complete backtest paths result? Give the formulas.
- **a2.** A strategy has daily Sharpe ratio $0.08$ over $T = 1000$ days, skewness $-1$ and kurtosis $7$. It was the best of $N = 50$ trials with variance of trial Sharpe ratios $V = 0.0016$. With $SR_0 = \sqrt{V}((1-\gamma)\Phi^{-1}(1-1/N) + \gamma\Phi^{-1}(1-1/(Ne)))$, $\gamma = 0.5772$, $\Phi^{-1}(0.98) = 2.0537$ and $\Phi^{-1}(1-1/(50e)) = 2.4393$, compute $PSR(0)$, $SR_0$ and the deflated Sharpe ratio. State the conclusion. A calculator with the standard normal distribution function is allowed.

**Form B**

- **b1.** Combinatorial purged cross-validation splits the history into $N = 8$ groups and tests on $k = 3$ of them at a time. How many train and test splits are there, in how many splits does a given group serve as a test group, and how many complete backtest paths result? Give the formulas.
- **b2.** A strategy has daily Sharpe ratio $0.12$ over $T = 750$ days, skewness $-0.8$ and kurtosis $6$. It was the best of $N = 20$ trials with variance of trial Sharpe ratios $V = 0.0036$. With $SR_0 = \sqrt{V}((1-\gamma)\Phi^{-1}(1-1/N) + \gamma\Phi^{-1}(1-1/(Ne)))$, $\gamma = 0.5772$, $\Phi^{-1}(0.95) = 1.6449$ and $\Phi^{-1}(1-1/(20e)) = 2.0881$, compute $PSR(0)$, $SR_0$ and the deflated Sharpe ratio. State the conclusion. A calculator with the standard normal distribution function is allowed.

**Explain (both forms).** Explain what the deflated Sharpe ratio corrects for and what you must record during research to be able to compute it.
