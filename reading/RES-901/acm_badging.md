# Artifact Review and Badging: Assignment Sheets

`RES-901` · Association for Computing Machinery · ACM policy, version 1.1, 2020 · [course reading page](README.md) · [test forms](acm_badging.tests.md) · [answer key](acm_badging.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Artifact badges and the terms repeatable, reproducible, replicable

`RES-901/acm_badging/u01` · read: The whole policy, version 1.1: terminology, then the badges Artifacts Evaluated (Functional, Reusable), Artifacts Available, Results Reproduced and Results Replicated · 3 hours

**Before reading, attempt these two questions.**

1. In version 1.1 of the policy, what separates a reproduced result from a replicated one?
2. Does putting code in a public place earn the Artifacts Available badge, and does that badge mean the code works?

**Worked example.** A paper's package is a public Git repository on a code hosting site. It has a README, one command that builds a container and regenerates all six figures from raw data, and the venue's evaluators ran it and obtained the six figures with values within 2% of the paper's. Which badges does it qualify for under version 1.1, and what is missing for the rest?

1. Artifacts Evaluated, Functional: the package is documented, consistent with the paper, complete (it covers every figure) and exercisable (it ran for the evaluators). Qualifies.
2. Artifacts Evaluated, Reusable: needs more than Functional, namely careful documentation and structure that make reuse and repurposing easy. Not shown by the description.
3. Artifacts Available: a code hosting repository is not an archival repository. Missing: a deposit in an archive that issues a DOI, cited in the paper.
4. Results Reproduced: a team other than the authors obtained the main results using the authors' artifact, within tolerance. Qualifies; exact equality is not required.

Answer: Functional and Results Reproduced. Available needs an archival deposit with a DOI. Reusable needs documentation and structure beyond what is described.

**Now you, with some steps given.** For this course, the author runs the artifact's one command on a fresh continuous integration runner and all figures match the preprint within 5%. No one else has run it. The repository is public and a tagged release is deposited in an archive with a DOI. Using the policy's terms, what has been shown, and which badge criteria does the package meet?

1. The same team ran the same setup, even though the machine was clean: in the policy's terms that is repeatability.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain what each badge certifies and which of them a single author working alone can and cannot obtain evidence for.

Sit it: `make sit UNIT=RES-901/acm_badging/u01`
