# PC-91633 work log

Yaolong Shen · East China Normal University  
31 December 2026, UTC+8. Times are approximate. This is a research summary.

* 20:41–20:42. Read [the proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/15977), searched the issue index by number and topic, and consulted the papers linked in the [source list](README.md). Used pdftotext to inspect the original problem and Theorem 1 on positive-coefficient polynomials.
* 20:42–20:44. A direct finite spectrum has late recurrences. Used linear randomized rounding in one direction and independent uniform variables to suppress all lattice recurrences in the other direction. First developed a compact measure formulation with convergent linear programming bounds. The mean condition required a small inward tilt and a degree allowance.
* 20:44–20:45. Examined explicit upper estimates using a slit domain and lower estimates by truncating a continuous law. These estimates left a gap. Found a potential taking two constant values on separated arcs of the circle. The comparison principle and the positive-coefficient realization theorem give matching exponents, making the preliminary numerical optimization unnecessary.
* 20:45–20:46. Checked the square-root branch, the singularities at the ends of the arcs, the comparison at infinity, the sign of the one-sided radial slope and the exact mean and width constraints. Extended the proof to every fixed ratio greater than two. Derived a positive series with a geometric tail estimate for the specified ratio.
* Numerical check. Ran `python -IBS rate.py` under CPython 3.12.14. Using 512 series terms and 64 terms before bracketing each arctangent gives an interval of width 10^(-30) around 2.498348127732516536096773752365. See [the output](check_output.txt).

OpenAI GPT-6 via Codex with parallel research agents assisted with derivation, writing, implementation and verification. Other tools included PowerShell, GitHub CLI, pdftotext and Python's standard library.
