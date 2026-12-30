# Advances in Financial Machine Learning: Answer Key

`QNT-801` · [assignment sheets](afml.md) · [test forms](afml.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Labels that overlap, sample uniqueness and purged k-fold

**Opening questions**

1. On each day count the labels in force (concurrency); a label's average uniqueness is the mean of 1/concurrency over its own days. Concurrency by day is 1, 1, 2, 2, 2. Label 1: $(1 + 1 + 1/2)/3 = 5/6$. Label 2: $(1/2 + 1/2 + 1/2)/3 = 1/2$. Label 3: $1/2$.
2. The stop-loss on day 3 (-1.3 percent is beyond -1 percent) before the profit barrier is reached on day 4. The label is -1, and its span is 3 days, not 5.

**The steps left to you**

1. Do the same for fold 1, which has no observations before it.
2. Do the same for fold 3, which has no observations after it.
3. Add the removed counts.

Answer: Training sizes 389, 384 and 395. Removed: $11 + 16 + 5 = 32$.

**Form A**

- **a1.** Fold 3 tests 500 to 749 (labels use days up to 769). Purged: 480 to 499 (20) and 750 to 769 (20); embargo 770 to 784 (15); training size $1500 - 250 - 55 = 1195$. Fold 1: only the 35 after it are removed, training size 1215. Fold 6: only the 20 before it, training size 1230. Total removed: $35 + 4 \cdot 55 + 20 = 275$.
- **a2.** Concurrency on days 1 to 7: 1, 2, 3, 2, 1, 2, 1. Uniqueness: label 1 $(1 + 1/2 + 1/3)/3 = 11/18$; label 2 $(1/2 + 1/3 + 1/2)/3 = 4/9$; label 3 $(1/3 + 1/2 + 1 + 1/2)/4 = 7/12$; label 4 $(1/2 + 1)/2 = 3/4$. Mean $43/72 = 0.597$. The observations are not independent, so a standard bootstrap draws far more redundant samples than its size suggests; draw fewer samples per tree (about the mean uniqueness as a fraction) or use a sequential bootstrap, and weight by uniqueness.

**Form B**

- **b1.** Fold 2 tests 300 to 599 (labels use days up to 614). Purged: 285 to 299 (15) and 600 to 614 (15); embargo 615 to 626 (12); training size $1200 - 300 - 42 = 858$. Fold 1: only the 27 after it are removed, training size 873. Fold 4: only the 15 before it, training size 885. Total removed: $27 + 2 \cdot 42 + 15 = 126$.
- **b2.** Concurrency on days 1 to 8: 1, 2, 2, 2, 2, 2, 1, 1. Uniqueness: label 1 $(1 + 1/2 + 1/2 + 1/2)/4 = 5/8$; label 2 $(1/2 + 1/2)/2 = 1/2$; label 3 $(1/2 + 1/2 + 1/2)/3 = 1/2$; label 4 $(1/2 + 1/2 + 1 + 1)/4 = 3/4$. Mean $19/32 = 0.594$. Label 4 gets the largest weight: more of its return is information no other label shares, so it adds the most independent evidence.

**Explanation: one point for each**

- Labels are built from returns over a horizon, so labels of nearby observations share the same future returns and are not independent.
- With ordinary k-fold, training observations next to the test block carry information about test labels, which inflates the score.
- Purging removes every training observation whose label interval overlaps the interval of any test label.
- The embargo removes a further stretch of training observations right after the test block, because serially correlated features can leak forward even without label overlap.
- The folds are not shuffled, and every preprocessing step (scaling, feature selection) is fitted on the training part only.

## u02: Backtest overfitting, combinatorial purged cross-validation and the deflated Sharpe ratio

**Opening questions**

1. It is the maximum of 100 noisy estimates, which is positive and large by selection alone. It should be compared with the expected maximum Sharpe ratio of that many unskilled trials, which grows with the number of trials and the variance across them.
2. Many backtest paths, each assembled from out-of-sample predictions of different train and test splits. That gives a distribution of the performance statistic instead of one value, so it is harder to overfit a single path.

**The steps left to you**

1. Evaluate $SR_0 = 0.05(0.4228 \cdot 2.3263 + 0.5772 \cdot 2.6802)$.
2. Recompute the statistic with $\hat{SR} - SR_0$ in the numerator and apply $\Phi$.

Answer: $SR_0 = 0.1265$. Statistic $(0.10 - 0.1265) \cdot 22.338/1.0296 = -0.576$, so $DSR = \Phi(-0.576) = 0.282$. The strategy is not distinguishable from the best of 100 unskilled trials.

**Form A**

- **a1.** Splits: $\binom{10}{2} = 45$. A given group is tested in $\binom{9}{1} = 9$ splits. Each split tests $k$ of the $N$ groups, so the paths number $\frac{k}{N}\binom{N}{k} = \frac{2}{10} \cdot 45 = 9$.
- **a2.** Variance term: $1 + 0.08 + 1.5 \cdot 0.0064 = 1.0896$. $PSR(0) = \Phi(0.08\sqrt{999}/\sqrt{1.0896}) = \Phi(2.422) = 0.992$. $SR_0 = 0.04(0.4228 \cdot 2.0537 + 0.5772 \cdot 2.4393) = 0.0911$. $DSR = \Phi((0.08 - 0.0911)\sqrt{999}/\sqrt{1.0896}) = \Phi(-0.335) = 0.369$. Looked at alone the strategy seems significant; after accounting for 50 trials it is not (far below 0.95).

**Form B**

- **b1.** Splits: $\binom{8}{3} = 56$. A given group is tested in $\binom{7}{2} = 21$ splits. Paths: $\frac{k}{N}\binom{N}{k} = \frac{3}{8} \cdot 56 = 21$.
- **b2.** Variance term: $1 + 0.096 + 1.25 \cdot 0.0144 = 1.114$. $PSR(0) = \Phi(0.12\sqrt{749}/\sqrt{1.114}) = \Phi(3.112) = 0.999$. $SR_0 = 0.06(0.4228 \cdot 1.6449 + 0.5772 \cdot 2.0881) = 0.1140$. $DSR = \Phi((0.12 - 0.1140)\sqrt{749}/\sqrt{1.114}) = \Phi(0.154) = 0.561$. Barely better than a coin flip against the best of 20 unskilled trials; not significant at 0.95.

**Explanation: one point for each**

- A Sharpe ratio is an estimate with sampling error that depends on the track length and on the skewness and kurtosis of returns; the probabilistic Sharpe ratio turns it into a probability of exceeding a benchmark.
- Choosing the best of many trials biases the reported Sharpe ratio upwards (selection under multiple testing).
- The expected maximum Sharpe ratio of $N$ unskilled trials grows with $N$ and with the variance of Sharpe ratios across trials.
- The deflated Sharpe ratio is the probabilistic Sharpe ratio with that expected maximum as the benchmark.
- So every trial must be logged: the number of (effectively independent) trials and the variance of their Sharpe ratios are inputs, and a backtest reported without them cannot be judged.
