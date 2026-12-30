# Mandarin: Level Checks and the Two Defences

## Before the defences

| Check | How | Pass |
| :--- | :--- | :---: |
| Tone test | 50 two-syllable words you have not studied, by at least four voices, one hearing each. Both tones of a word must be right | 45 of 50 |
| Listening check | The listening section of an HSK Level 4 paper that is not on the defence list | 27 of 45 |
| Speaking hours | [`SPEAKING_LOG.md`](../04_assignments/SPEAKING_LOG.md) | 100 h |

## The listening defence

The beacon picks one of three official papers, H41001, H41002 or H41003, from [`ledger/defence_bank.json`](../../ledger/defence_bank.json). None of the three is opened before that.

1. The printed choices are turned into pinyin with a dictionary tool and shown on screen. The course teaches no characters, so the paper would otherwise test reading as well.
2. The recording is played once. There are 45 questions in about 30 minutes.
3. The answers are marked against the key printed in the paper. 27 of 45 passes.

**Open point.** Each paper was opened on 2026-12-30 and holds the listening transcript and the answer key. The original sound files for these three were not found that day. If they cannot be found by quarter 9, the printed transcript is voiced once by two synthetic voices at normal speed, and the published result says so.

**What a pass shows.** The publisher of the HSK set Level 4 beside CEFR B2. The German association of Chinese teachers disagreed in 2010 and put it at A2 ([statement](https://www.fachverband-chinesisch.de/fileadmin/user_upload/Der_Verband/Offizielle_Statements/FaCh_2010_HSK-Erklaerung_en.pdf)). A pass is therefore reported as HSK Level 4 listening, and no CEFR level is claimed for it.

## The speaking defence

The beacon picks a situation. You hold it for 20 minutes, unscripted, with an AI voice partner, in one recorded take. The recording is then scored by two different AI models, each in a fresh session that has not seen the other's answer. Each criterion is placed at a CEFR level with a quoted example. The defence passes only if both models place at least four of the five criteria at B1 or above and none below A2. The prompts and full outputs are published with the recording.

| # | Criterion | B1 means |
| :-: | :--- | :--- |
| 1 | Interaction | Opens, keeps up and closes a conversation on familiar matters; asks as well as answers |
| 2 | Fluency | Keeps going understandably, with pauses to plan that do not break the talk |
| 3 | Range | Enough words to get by on family, work, travel and current events, going round what is missing |
| 4 | Accuracy | Everyday patterns are mostly right; errors do not hide the meaning |
| 5 | Sound | Tones and sounds are clear enough that a listener rarely has to ask again |

For criterion 5 the models are given ten single words cut from the recording as well as the whole, because in a full sentence a model can guess the word and miss the tone.

This scoring has not been validated against trained examiners, and AI is weaker on tones than on grammar. The recording is public so that any Mandarin speaker can disagree with the verdict.

| Check | Date | Tone test | Listening | Speaking hours |
| :-: | :--- | :---: | :---: | :---: |
| 1 | `YYYY-MM-DD` | - | - | - |
| 2 | `YYYY-MM-DD` | - | - | - |
