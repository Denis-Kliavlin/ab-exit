# 48. The Expanded Formula with Averaging

> Plain-text copy of https://docs.ab-exit.com/en/10-usa/048-w2-data-source/ · build 2026-12-24 09:30 UTC · commit 3e15c84 · all chapters: https://docs.ab-exit.com/raw/en/index.md
>
> **The rule, exactly.** Before an election each citizen chooses: to vote — or to take a payment and not vote in that election. The payment is a percentage of the median income, set by referendum; there is no fixed sum. One ballot is one vote, with no multiplier in the count; the vote is amplified only in that each ballot's share grows as others step out. The budget pays under law; a candidate never pays. Only a referendum of all citizens — simple majority, no quorum — introduces, changes or repeals the rule.
>
> The protocol has been introduced nowhere and no pilot has been run: shares, turnout and outcome figures in the chapters are estimates, and the protocol promises nobody an election victory. If a chapter says otherwise, [Exact Answers](/01-introduction/001d-exact-answers.md) and [the Charter](/08-implementation/048m-charter.md) are correct. For a candidate: [ten questions and ten steps](/08-implementation/048n-underdog-questions.md). For a citizen, a mayor, a finance officer, a donor, a journalist, a scholar, a lawyer: [answers by role](/01-introduction/001e-by-role.md). Everything in force in one file: [llms-full.txt](https://docs.ab-exit.com/llms-full.txt).

**Chapter:** 09
**File version:** v1
**Date:** 2026-06-11
**Source:** v6.53 §2, §3

---

*How to read this chapter (note of 02.10.2026). The text contains wording that is easy to misread: the efficiency bonus has been removed. The exact-answers sheet 1d and the charter 048m are in force.*

D = M̄ × 1.5 × 1 %

**Where M̄ is the three-year average with CPI correction:**

M̄ = (M₁ × CPI₁ + M₂ × CPI₂ + M₃) / 3

- **M₃** — the W-2 median for the last available year (current)
- **M₂** — the W-2 median for the previous year × CPI correction for 1 year
- **M₁** — the W-2 median for 2 years ago × CPI correction for 2 years
- **CPI** — the consumer price index (published by the BLS monthly)

**The starting period:**

- First cycle: M̄ = M₃ (one year, no averaging)
- Second cycle: M̄ = (M₂ × CPI₂ + M₃) / 2
- Third cycle and onwards: the full three-year formula

---

---

### Phase 1: The base dividend (D_base)

D_base = M̄ × 1.5 × 1 %

- Paid **1 day before the election**
- From a fund formed in advance
- Source: the city budget

### Phase 2: The efficiency bonus (B)

B = max(0, Budget_plan − Budget_fact) × 30 % / N

- **Budget_plan** — the planned budget for the cycle
- **Budget_fact** — actual spending for the cycle
- **N** — the number of dividend recipients
- Paid **6 months** after the election
- After an independent audit (GAAP)

### The total dividend for the cycle:

D_total = D_base + B

---
