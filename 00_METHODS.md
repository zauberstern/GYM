# Study Methods

Each method below is tied to a published source, to the place it is applied in this repository, and to the number that would show it is not working here. Lab findings do not always transfer to one adult studying alone, so every method is treated as a hypothesis that the program's own data can contradict.

Every reference in this file was checked against OpenAlex on 2026-12-29; the DOIs are in the reference list.

## Methods in use

| # | Method | What the research found | Where it is applied | How it is checked here |
| :-: | :--- | :--- | :--- | :--- |
| 1 | **Retrieval practice** | Testing yourself beats re-reading for retention a week later, even though re-reading feels better at the time (Roediger & Karpicke, 2006). Rated one of two high-utility techniques in a review of ten (Dunlosky et al., 2013) | Lecture notes are written from memory; recall cards in every reading guide; `make review` daily | Measured recall on due cards, from `ledger/reviews.jsonl` |
| 2 | **Spacing** | Spreading study over time beats massing it; the best gap grows with how long you need to remember (Cepeda et al., 2006) | The scheduler in `scripts/gym_fsrs.py`; missed problems are re-solved after 1, 4 and 14 days | Predicted versus measured recall (calibration) on the dashboard |
| 3 | **Relearning to a criterion** | Recalling an item correctly once is not enough; about three correct recalls across spaced sessions gives durable retention at reasonable cost (Rawson & Dunlosky, 2011) | A card counts as retained after 3 consecutive correct spaced recalls and a stability of 21 days | Count of retained cards per course |
| 4 | **Interleaving** | Mixing problem types in practice lowers scores during practice and raises them on a later test (Rohrer & Taylor, 2007; Rohrer, Dedrick & Stershic, 2015) | Two different courses in each day's deep-work blocks; mixed-topic problem sets in `ALG-601` | Spread of weekly hours across courses; mock scores on mixed sets |
| 5 | **Attempt before instruction** | Trying to answer before being taught improves learning of the answer, even when the attempt fails (Kornell, Hays & Bjork, 2009) | 20 minutes on a problem before any hint; two written questions before each reading | Share of error-log entries that recur |
| 6 | **Short tests between segments** | Brief quizzes between lecture segments reduced mind-wandering and improved the final test (Szpunar, Khan & Schacter, 2013) | A 5-minute closed-book check between deep-work blocks | Not measured separately |
| 7 | **Self-explanation** | Prompting learners to explain steps to themselves has a moderate positive effect across 64 studies (Bisra et al., 2018) | Design documents, postmortems, one-page lecture notes, `til/` entries | Whether the note can be reproduced closed-book a week later |
| 8 | **Deliberate practice with feedback** | Expert performance is built by practice aimed at specific weaknesses with immediate feedback (Ericsson, Krampe & Tesch-Römer, 1993). Practice time alone explains a minority of skill differences, and very little in professional settings (Macnamara, Hambrick & Oswald, 2014) | Error logs per course; drills chosen from the error log, not from what is comfortable | Mock-exam scores over time, not hours |
| 9 | **Short rests in motor practice** | In early skill learning, gains appeared during 10-second rests between 10-second practice bouts (Bönstrup et al., 2019). This is one lab task with a keyboard sequence | Piano sessions alternate short repetitions with short pauses | Weekly recording compared with the previous week |
| 10 | **Four strands for language** | A balanced course gives roughly equal time to meaning-focused input, meaning-focused output, language-focused study and fluency practice (Nation, 2007). This is a design principle, not an experimental result | `GER-402` weekly plan splits time four ways | Mock exam section scores: reading, listening, writing, speaking |
| 11 | **If-then plans** | Deciding in advance when and where to act raises follow-through (Gollwitzer & Sheeran, 2006) | Monday plan names the session and the time, not just the goal | Planned versus logged sessions per week |

## Why hours are not the measure

Two findings shape how this program reports progress.

**Performance during study is a poor guide to learning.** Conditions that make practice feel smooth often produce less durable learning, and conditions that feel harder often produce more (Soderstrom & Bjork, 2015). Learners also systematically overrate what they know when the answer is in front of them (Koriat & Bjork, 2005), and the least skilled overrate the most (Kruger & Dunning, 1999).

**So the program trusts delayed, closed-book and third-party measures.** In order of trust:

1. Outside results (tiers A1, A2 and B in [`00_REQUIREMENTS.md`](00_REQUIREMENTS.md)).
2. Timed mock-exam scores, logged with `make score`.
3. Measured recall on spaced cards.
4. Logged hours, which show effort and nothing else.

The dashboard shows them in that order.

## What was removed, and why

The earlier version of this file made claims that the sources do not support. They are listed so the change is visible.

| Earlier claim | Problem | Now |
| :--- | :--- | :--- |
| Pretesting "primes encoding 1.5 to 2 times" | No such general multiplier exists in the cited papers | Method 5, stated without a multiplier |
| Micro-breaks trigger "20 times neural replay" for piano and Excel practice | The replay finding comes from brain recordings during one simple lab task; nothing links it to Excel work | Method 9, limited to piano and labelled as a single lab result |
| Analogies "double transfer" | One training study in negotiation, generalised to all subjects | Dropped as a rule; analogies are still used in notes |
| The scheduler needs "20 to 30% fewer reviews" | That comparison is for the full FSRS model with fitted parameters; this repository uses a simplified version with default parameters | The scheduler's accuracy is measured here instead of assumed |
| 100-hour weeks with a 5.5-hour daily cap on hard work | The two statements conflict, and the weekly figure has no support | 45-hour cap, 4 hours of deep work a day ([`00_SCHEDULE.md`](00_SCHEDULE.md)) |

## The scheduler

`scripts/gym_fsrs.py` uses the forgetting curve from FSRS version 4, `R(t) = 1 / (1 + t / (9 S))`, where `S` is stability in days and a review is scheduled when predicted recall falls to 90% (Ye, Su & Cao, 2022, describe the model family). The update rules for difficulty and stability are a simplified version with fixed default parameters; they are not fitted to this student's data. For that reason every review is written to `ledger/reviews.jsonl` with the recall the model predicted, and the dashboard reports predicted against measured recall. If measured recall on due cards sits well away from 90% after 200 reviews, the parameters need fitting or the cards need rewriting.

## References

1. Bisra, K., Liu, Q., Nesbit, J. C., Salimi, F., & Winne, P. H. (2018). Inducing self-explanation: a meta-analysis. *Educational Psychology Review*. doi:10.1007/s10648-018-9434-x
2. Bönstrup, M., Iturrate, I., Thompson, R., Cruciani, G., Censor, N., & Cohen, L. G. (2019). A rapid form of offline consolidation in skill learning. *Current Biology*. doi:10.1016/j.cub.2019.02.049
3. Cepeda, N. J., Pashler, H., Vul, E., Wixted, J. T., & Rohrer, D. (2006). Distributed practice in verbal recall tasks. *Psychological Bulletin*. doi:10.1037/0033-2909.132.3.354
4. Dunlosky, J., Rawson, K. A., Marsh, E. J., Nathan, M. J., & Willingham, D. T. (2013). Improving students' learning with effective learning techniques. *Psychological Science in the Public Interest*. doi:10.1177/1529100612453266
5. Ericsson, K. A., Krampe, R. T., & Tesch-Römer, C. (1993). The role of deliberate practice in the acquisition of expert performance. *Psychological Review*. doi:10.1037/0033-295x.100.3.363
6. Gollwitzer, P. M., & Sheeran, P. (2006). Implementation intentions and goal achievement. *Advances in Experimental Social Psychology*. doi:10.1016/s0065-2601(06)38002-1
7. Koriat, A., & Bjork, R. A. (2005). Illusions of competence in monitoring one's knowledge during study. *Journal of Experimental Psychology: Learning, Memory, and Cognition*. doi:10.1037/0278-7393.31.2.187
8. Kornell, N., Hays, M. J., & Bjork, R. A. (2009). Unsuccessful retrieval attempts enhance subsequent learning. *Journal of Experimental Psychology: Learning, Memory, and Cognition*. doi:10.1037/a0015729
9. Kruger, J., & Dunning, D. (1999). Unskilled and unaware of it. *Journal of Personality and Social Psychology*. doi:10.1037/0022-3514.77.6.1121
10. Macnamara, B. N., Hambrick, D. Z., & Oswald, F. L. (2014). Deliberate practice and performance in music, games, sports, education, and professions. *Psychological Science*. doi:10.1177/0956797614535810
11. Nation, P. (2007). The four strands. *Innovation in Language Learning and Teaching*. doi:10.2167/illt039.0
12. Pencavel, J. (2014). The productivity of working hours. *The Economic Journal*. doi:10.1111/ecoj.12166
13. Rawson, K. A., & Dunlosky, J. (2011). Optimizing schedules of retrieval practice for durable and efficient learning. *Journal of Experimental Psychology: General*. doi:10.1037/a0023956
14. Roediger, H. L., & Karpicke, J. D. (2006). Test-enhanced learning. *Psychological Science*. doi:10.1111/j.1467-9280.2006.01693.x
15. Rohrer, D., & Taylor, K. (2007). The shuffling of mathematics problems improves learning. *Instructional Science*. doi:10.1007/s11251-007-9015-8
16. Rohrer, D., Dedrick, R. F., & Stershic, S. (2015). Interleaved practice improves mathematics learning. *Journal of Educational Psychology*. doi:10.1037/edu0000001
17. Soderstrom, N. C., & Bjork, R. A. (2015). Learning versus performance. *Perspectives on Psychological Science*. doi:10.1177/1745691615569000
18. Szpunar, K. K., Khan, N. Y., & Schacter, D. L. (2013). Interpolated memory tests reduce mind wandering and improve learning of online lectures. *PNAS*. doi:10.1073/pnas.1221764110
19. Watson, N. F., et al. (2015). Recommended amount of sleep for a healthy adult. *Sleep*. doi:10.5665/sleep.4716
20. Ye, J., Su, J., & Cao, Y. (2022). A stochastic shortest path algorithm for optimizing spaced repetition scheduling. *KDD '22*. doi:10.1145/3534678.3539081

## Public work

Code for the courses lives in its own repositories, outside this one, and is registered in `20_VENTURES_AND_GITHUB/portfolio_registry.yaml` in the parent workspace. A repository is ready to be linked as evidence when:

1. it builds and runs from one documented command;
2. any performance claim states the hardware, the method and the raw numbers;
3. its tests run in CI and the CI log is public;
4. its README says plainly what works, what does not and what was not attempted.
