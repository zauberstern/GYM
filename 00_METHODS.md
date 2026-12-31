# Study Methods

Each method below is tied to a published source, to the place it is applied in this repository, and to the number that would show it is not working here. Lab findings do not always transfer to one adult studying alone, so every method is treated as a hypothesis that the program's own data can contradict.

Every reference in this file was checked against OpenAlex on 2026-12-29; the DOIs are in the reference list.

## The case for learning this way

Eight findings carry the argument on the front page. Each is given with the number it rests on and the reason to be careful with it. None of them tested one adult working alone with an AI model for several years, so together they justify the design and do not prove it. The outside results have to do that.

| Claim | Study | What was measured | Reason for care |
| :--- | :--- | :--- | :--- |
| **Doing beats listening** | Freeman et al., 2014 | Across 225 studies of undergraduate science, engineering and mathematics, students in traditional lectures were 1.5 times as likely to fail as students in active classes | The active classes had teachers and classmates. This program has neither |
| **A smooth lecture flatters** | Deslauriers et al., 2019 | 149 Harvard physics students, each taught both ways. Test scores were 0.46 standard deviations higher after active classes; the feeling of having learned was 0.56 lower | Two class meetings in one subject at one university |
| **A well-built AI tutor can beat a good class** | Kestin et al., 2025 | 194 Harvard physics students, each taught both ways. The median gain with the tutor was more than double that of an active class, in a median of 49 minutes against 60 | Two lessons on material new to the students, tested straight away. The tutor was given worked solutions and prompts written by the instructors; a general chatbot is not that |
| **A plain chatbot can do harm** | Bastani et al., 2025 | Nearly a thousand pupils at one Turkish high school. Practice grades rose 48% with an ordinary chatbot, then exam grades fell 17% below classmates who never had it | A tutor that gave hints removed most of the harm, but it did not raise exam grades either |
| **A problem before the lesson** | Sinha & Kapur, 2021 | Across 53 studies, trying a problem before being taught beat the reverse order for learning a new concept, by a moderate margin (g = 0.36) | The order reversed for children in grades 2 to 5 and for general skills. Instruction still has to follow |
| **Mixed practice** | Rohrer et al., 2020 | In a preregistered trial with 54 seventh-grade classes, mixed practice gave 61% on an unannounced test a month later, against 38% for practice in blocks | School mathematics; the authors list caveats of their own |
| **Recall beats re-reading** | Roediger & Karpicke, 2006 | After a week, students who read a passage 3.4 times on average and recalled it three times remembered 61%. Those who read it 14.2 times remembered 40% | Short prose passages. After five minutes, re-reading was ahead |
| **Setbacks that stay on the record** | Wang, Jones & Wang, 2019 | Among 1,184 young scientists near a funding line, those who just missed and stayed active wrote hit papers at a rate of 16.1%, against 13.3% for those who just won | More of those who missed left the field: a near miss added about a one in eight chance of disappearing from the funding system for good. The data are about careers, not study |

**What this decides about AI.** The two AI studies point the same way: the design of the help matters more than having it. So the model never goes first. A problem gets 20 minutes of unaided work before any hint, unit tests and exam papers are sat closed-book, and in a recorded defence the model asks the questions and the student answers them.

## Methods in use

| # | Method | What the research found | Where it is applied | How it is checked here |
| :-: | :--- | :--- | :--- | :--- |
| 1 | **Retrieval practice** | Testing yourself beats re-reading for retention a week later, even though re-reading feels better at the time (Roediger & Karpicke, 2006). Rated one of two high-utility techniques in a review of ten (Dunlosky et al., 2013) | Lecture notes are written from memory; recall cards in every reading guide; `make review` daily | Measured recall on due cards, from `ledger/reviews.jsonl` |
| 2 | **Spacing** | Spreading study over time beats massing it; the best gap grows with how long you need to remember (Cepeda et al., 2006) | The scheduler in `scripts/gym_fsrs.py`; missed problems are re-solved after 1, 4 and 14 days | Predicted versus measured recall (calibration) on the dashboard |
| 3 | **Relearning to a criterion** | Recalling an item correctly once is not enough; about three correct recalls across spaced sessions gives durable retention at reasonable cost (Rawson & Dunlosky, 2011) | A card counts as retained after 3 consecutive correct spaced recalls and a stability of 21 days | Count of retained cards per course |
| 4 | **Interleaving** | Mixing problem types in practice lowers scores during practice and raises them on a later test (Rohrer & Taylor, 2007; Rohrer, Dedrick & Stershic, 2015; Rohrer et al., 2020) | Two different courses in each day's deep-work blocks; mixed-topic problem sets in `ALG-601` | Spread of weekly hours across courses; mock scores on mixed sets |
| 5 | **Attempt before instruction** | Trying to answer before being taught improves learning of the answer, even when the attempt fails (Kornell, Hays & Bjork, 2009). For new concepts, a problem before the lesson beat the reverse order across 53 studies (Sinha & Kapur, 2021) | 20 minutes on a problem before any hint; two written questions before each reading | Share of error-log entries that recur |
| 6 | **Short tests between segments** | Brief quizzes between lecture segments reduced mind-wandering and improved the final test (Szpunar, Khan & Schacter, 2013) | A 5-minute closed-book check between deep-work blocks | Not measured separately |
| 7 | **Self-explanation** | Prompting learners to explain steps to themselves has a moderate positive effect across 64 studies (Bisra et al., 2018) | Design documents, postmortems, one-page lecture notes, `til/` entries | Whether the note can be reproduced closed-book a week later |
| 8 | **Deliberate practice with feedback** | Expert performance is built by practice aimed at specific weaknesses with immediate feedback (Ericsson, Krampe & Tesch-Römer, 1993). Practice time alone explains a minority of skill differences, and very little in professional settings (Macnamara, Hambrick & Oswald, 2014) | Error logs per course; drills chosen from the error log, not from what is comfortable | Mock-exam scores over time, not hours |
| 9 | **Short rests in motor practice** | In early skill learning, gains appeared during 10-second rests between 10-second practice bouts (Bönstrup et al., 2019). This is one lab task with a keyboard sequence | Piano sessions alternate short repetitions with short pauses | Weekly recording compared with the previous week |
| 10 | **Four strands for language** | A balanced course gives roughly equal time to meaning-focused input, meaning-focused output, language-focused study and fluency practice (Nation, 2007). This is a design principle, not an experimental result | `GER-402` weekly plan splits time four ways; `MAN-401` keeps the strands and drops reading and writing | Mock exam section scores: reading, listening, writing, speaking |
| 11 | **If-then plans** | Deciding in advance when and where to act raises follow-through (Gollwitzer & Sheeran, 2006) | Monday plan names the session and the time, not just the goal | Planned versus logged sessions per week |
| 12 | **A stated criterion before moving on** | Courses that require a set mastery level on each unit before the next one raised final exam scores in a meta-analysis of 108 studies, with larger effects on locally written tests than on standardised ones (Kulik, Kulik & Bangert-Drowns, 1990). Slavin (1987) found little effect on standardised measures, so the gain may be narrower than the headline figure | Every reading unit in [`reading/`](reading/README.md) has a closed-book test with a pass mark of 80%; `make reading` shows which units are open | Units passed against units planned for the quarter; mock and outside results for courses with many units passed |
| 13 | **Worked example, then a faded one, then alone** | Studying worked examples beats solving the same problems for novices (Sweller & Cooper, 1985); removing steps one at a time works better than switching straight to full problems (Renkl & Atkinson, 2003; Atkinson, Renkl & Merrill, 2003). The benefit shrinks and can reverse as skill grows (Kalyuga et al., 2003) | Each unit carries one worked problem, one with the last steps left out, then two test forms with no help | First-sitting scores. If they are above 90% across a source, skip its worked problems |
| 14 | **Questions before the reading** | Trying to answer questions before reading a passage improved later recall of the answers, even when the first attempt was wrong (Richland, Kornell & Kao, 2009) | Two questions head every unit and are answered before the book is opened; both become review cards | Recall of those cards at first review |
| 15 | **A second test, later, on new problems** | Retention depends on the gap between sessions, and the best gap is a fraction of the time the knowledge must last (Cepeda et al., 2008). Practice on a test transfers less well to new questions than to the same ones (Pan & Rickard, 2018), so a re-test on the same items overstates what was kept | A unit is "retained" only after a second sitting at least 7 days later on the other form; `make mixed` draws problems across all passed units | Second-sitting scores against first-sitting scores |
| 16 | **A prediction before each test** | Learners who judge their own answers too generously stop studying too early (Dunlosky & Rawson, 2012) | `make sit` asks for an expected score before it shows the problems, and the report compares the two | Mean gap between predicted and actual marks |
| 17 | **Three passes over a paper** | Keshav (2007) describes reading a paper in three passes of rising depth. This is practitioner advice, not an experiment | Paper units in `SYS-601`, `DBS-701`, `THY-801`, `QNT-801` and `RES-901` ask for the passes in that order | The unit's closed-book test |

Three cautions apply to the reading tests. Closed-book and open-book practice tests gave similar results a week later in one study (Agarwal et al., 2008), so the closed book here is as much about an honest measurement as about learning. Feedback after a test matters (Butler & Roediger, 2008), which is why every sitting is marked against its key at once. And points and badges have small average effects on learning and can displace interest in the task itself (Sailer & Homner, 2020; Deci, Koestner & Ryan, 1999), so XP is paid for verified sittings only and never for pages or minutes.

## Why hours are not the measure

Two findings shape how this program reports progress.

**Performance during study is a poor guide to learning.** Conditions that make practice feel smooth often produce less durable learning, and conditions that feel harder often produce more (Soderstrom & Bjork, 2015). Learners also systematically overrate what they know when the answer is in front of them (Koriat & Bjork, 2005), students taught by a polished lecture felt they had learned more while scoring lower (Deslauriers et al., 2019), and the least skilled overrate the most (Kruger & Dunning, 1999).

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

### References for the reading methods

These were checked by DOI against Crossref and OpenAlex on 2026-12-30, which confirms that each paper exists as cited. The one-line findings above are written from memory of the papers and were not re-read for this change.

21. Adesope, O. O., Trevisan, D. A., & Sundararajan, N. (2017). Rethinking the use of tests: a meta-analysis of practice testing. *Review of Educational Research*. doi:10.3102/0034654316689306
22. Agarwal, P. K., Karpicke, J. D., Kang, S. H. K., Roediger, H. L., & McDermott, K. B. (2008). Examining the testing effect with open- and closed-book tests. *Applied Cognitive Psychology*. doi:10.1002/acp.1391
23. Atkinson, R. K., Renkl, A., & Merrill, M. M. (2003). Transitioning from studying examples to solving problems. *Journal of Educational Psychology*. doi:10.1037/0022-0663.95.4.774
24. Barnett, S. M., & Ceci, S. J. (2002). When and where do we apply what we learn? *Psychological Bulletin*. doi:10.1037/0033-2909.128.4.612
25. Brunmair, M., & Richter, T. (2019). Similarity matters: a meta-analysis of interleaved learning and its moderators. *Psychological Bulletin*. doi:10.1037/bul0000209
26. Butler, A. C., & Roediger, H. L. (2008). Feedback enhances the positive effects and reduces the negative effects of multiple-choice testing. *Memory & Cognition*. doi:10.3758/MC.36.3.604
27. Cepeda, N. J., Vul, E., Rohrer, D., Wixted, J. T., & Pashler, H. (2008). Spacing effects in learning: a temporal ridgeline of optimal retention. *Psychological Science*. doi:10.1111/j.1467-9280.2008.02209.x
28. Chi, M. T. H., Bassok, M., Lewis, M. W., Reimann, P., & Glaser, R. (1989). Self-explanations: how students study and use examples in learning to solve problems. *Cognitive Science*. doi:10.1207/s15516709cog1302_1
29. Deci, E. L., Koestner, R., & Ryan, R. M. (1999). A meta-analytic review of experiments examining the effects of extrinsic rewards on intrinsic motivation. *Psychological Bulletin*. doi:10.1037/0033-2909.125.6.627
30. Dunlosky, J., & Rawson, K. A. (2012). Overconfidence produces underachievement. *Learning and Instruction*. doi:10.1016/j.learninstruc.2011.08.003
31. Kalyuga, S., Ayres, P., Chandler, P., & Sweller, J. (2003). The expertise reversal effect. *Educational Psychologist*. doi:10.1207/S15326985EP3801_4
32. Karpicke, J. D., & Blunt, J. R. (2011). Retrieval practice produces more learning than elaborative studying with concept mapping. *Science*. doi:10.1126/science.1199327
33. Keshav, S. (2007). How to read a paper. *ACM SIGCOMM Computer Communication Review*. doi:10.1145/1273445.1273458
34. Kornell, N., & Bjork, R. A. (2008). Learning concepts and categories: is spacing the "enemy of induction"? *Psychological Science*. doi:10.1111/j.1467-9280.2008.02127.x
35. Kulik, C.-L. C., Kulik, J. A., & Bangert-Drowns, R. L. (1990). Effectiveness of mastery learning programs: a meta-analysis. *Review of Educational Research*. doi:10.3102/00346543060002265
36. McDaniel, M. A., Howard, D. C., & Einstein, G. O. (2009). The read-recite-review study strategy. *Psychological Science*. doi:10.1111/j.1467-9280.2009.02325.x
37. Pan, S. C., & Rickard, T. C. (2018). Transfer of test-enhanced learning: meta-analytic review and synthesis. *Psychological Bulletin*. doi:10.1037/bul0000151
38. Rawson, K. A., Dunlosky, J., & Sciartelli, S. M. (2013). The power of successive relearning. *Educational Psychology Review*. doi:10.1007/s10648-013-9240-4
39. Renkl, A., & Atkinson, R. K. (2003). Structuring the transition from example study to problem solving in cognitive skill acquisition. *Educational Psychologist*. doi:10.1207/S15326985EP3801_3
40. Richland, L. E., Kornell, N., & Kao, L. S. (2009). The pretesting effect: do unsuccessful retrieval attempts enhance learning? *Journal of Experimental Psychology: Applied*. doi:10.1037/a0016496
41. Rowland, C. A. (2014). The effect of testing versus restudy on retention: a meta-analytic review of the testing effect. *Psychological Bulletin*. doi:10.1037/a0037559
42. Sailer, M., & Homner, L. (2020). The gamification of learning: a meta-analysis. *Educational Psychology Review*. doi:10.1007/s10648-019-09498-w
43. Slavin, R. E. (1987). Mastery learning reconsidered. *Review of Educational Research*. doi:10.3102/00346543057002175
44. Sweller, J., & Cooper, G. A. (1985). The use of worked examples as a substitute for problem solving in learning algebra. *Cognition and Instruction*. doi:10.1207/s1532690xci0201_3

### References for the case

Read on 2026-12-31. The figures for Kestin, Deslauriers and Wang come from the published full text, those for Bastani from the authors' full-text preprint and the published abstract, and those for Rohrer (2020) and Sinha from the published abstracts. Freeman's come from the published abstract. The figures for Roediger & Karpicke (reference 14) come from the full text of its second experiment.

45. Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö., & Mariman, R. (2025). Generative AI without guardrails can harm learning: evidence from high school mathematics. *PNAS*. doi:10.1073/pnas.2422633122
46. Deslauriers, L., McCarty, L. S., Miller, K., Callaghan, K., & Kestin, G. (2019). Measuring actual learning versus feeling of learning in response to being actively engaged in the classroom. *PNAS*. doi:10.1073/pnas.1821936116
47. Freeman, S., Eddy, S. L., McDonough, M., et al. (2014). Active learning increases student performance in science, engineering, and mathematics. *PNAS*. doi:10.1073/pnas.1319030111
48. Kestin, G., Miller, K., Klales, A., Milbourne, T., & Ponti, G. (2025). AI tutoring outperforms in-class active learning: an RCT introducing a novel research-based design in an authentic educational setting. *Scientific Reports*. doi:10.1038/s41598-025-97652-6
49. Rohrer, D., Dedrick, R. F., Hartwig, M. K., & Cheung, C.-N. (2020). A randomized controlled trial of interleaved mathematics practice. *Journal of Educational Psychology*. doi:10.1037/edu0000367
50. Sinha, T., & Kapur, M. (2021). When problem solving followed by instruction works: evidence for productive failure. *Review of Educational Research*. doi:10.3102/00346543211019105
51. Wang, Y., Jones, B. F., & Wang, D. (2019). Early-career setback and future career impact. *Nature Communications*. doi:10.1038/s41467-019-12189-3

## Public work

Code for the courses lives in its own repositories, outside this one, and is registered in `20_VENTURES_AND_GITHUB/portfolio_registry.yaml` in the parent workspace. A repository is ready to be linked as evidence when:

1. it builds and runs from one documented command;
2. any performance claim states the hardware, the method and the raw numbers;
3. its tests run in CI and the CI log is public;
4. its README says plainly what works, what does not and what was not attempted.
