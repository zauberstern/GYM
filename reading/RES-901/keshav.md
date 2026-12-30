# How to Read a Paper: Assignment Sheets

`RES-901` · S. Keshav · ACM SIGCOMM Computer Communication Review, volume 37, number 3, July 2007 · [course reading page](README.md) · [test forms](keshav.tests.md) · [answer key](keshav.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: The three-pass method and the literature survey

`RES-901/keshav/u01` · read: Whole paper: the three passes, and the section on doing a literature survey · 3 hours

**Before reading, attempt these two questions.**

1. What should you be able to say about a paper after ten minutes with it, before deciding whether to read on?
2. What is the test that you have finished the deepest reading of a paper?

**Worked example.** You must fill a gap matrix. A search gives 30 candidate papers. Assume a first pass costs 10 minutes, a second pass 1 hour and a third pass 4 hours. After the first pass you keep 12 papers for a second pass, and 3 of those for a third pass. How many hours does the reading take, and what does each pass put into the matrix?

1. First pass on all 30: $30 \times 10 = 300$ minutes, which is 5 hours. It gives category, context and claimed contribution, enough to drop 18 papers with a one-line reason each.
2. Second pass on 12: $12 \times 1 = 12$ hours. It gives the content of the figures and the main evidence, enough to fill the columns for assumptions and results.
3. Third pass on 3: $3 \times 4 = 12$ hours. It gives the hidden assumptions and failure modes of the papers your work competes with directly.
4. Total: $5 + 12 + 12 = 29$ hours.

Answer: 29 hours. First pass: keep or drop with a reason. Second pass: assumptions and evidence. Third pass: hidden assumptions and failure modes of the closest work.

**Now you, with some steps given.** A paper's title and abstract match your topic exactly. On the first pass you find that its evaluation section has one graph with no axis labels, and that it cites none of the four papers you already know to be central. What do you do with it, and what do you record?

1. The first pass ends with a decision: stop, read on later, or go to a second pass.
2. Unlabelled axes and missing central references are the signs of careless work that the first pass is meant to catch.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain to a new research student how the three passes differ in goal and cost, and how you decide when to stop.

Sit it: `make sit UNIT=RES-901/keshav/u01`
