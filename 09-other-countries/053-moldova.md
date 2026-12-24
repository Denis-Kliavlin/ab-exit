# 53. Moldova: the opportunity

> Plain-text copy of https://docs.ab-exit.com/en/09-other-countries/053-moldova/ · build 2026-12-24 09:30 UTC · commit 3e15c84 · all chapters: https://docs.ab-exit.com/raw/en/index.md
>
> **The rule, exactly.** Before an election each citizen chooses: to vote — or to take a payment and not vote in that election. The payment is a percentage of the median income, set by referendum; there is no fixed sum. One ballot is one vote, with no multiplier in the count; the vote is amplified only in that each ballot's share grows as others step out. The budget pays under law; a candidate never pays. Only a referendum of all citizens — simple majority, no quorum — introduces, changes or repeals the rule.
>
> The protocol has been introduced nowhere and no pilot has been run: shares, turnout and outcome figures in the chapters are estimates, and the protocol promises nobody an election victory. If a chapter says otherwise, [Exact Answers](/01-introduction/001d-exact-answers.md) and [the Charter](/08-implementation/048m-charter.md) are correct. For a candidate: [ten questions and ten steps](/08-implementation/048n-underdog-questions.md). For a citizen, a mayor, a finance officer, a donor, a journalist, a scholar, a lawyer: [answers by role](/01-introduction/001e-by-role.md). Everything in force in one file: [llms-full.txt](https://docs.ab-exit.com/llms-full.txt).

**Chapter:** 09 — Country implementations
**File version:** v1
**Date:** 2026-06-13
**Status:** Done — replaces the placeholder
**Source:** written by Claude (Cowork, session after 33). Empirics — the elections of 28 September 2025, BNS and Moldovan government statistics, reports by IFES, Recorded Future and Euromaidan Press.

---

## 53.1. Why Moldova is the best proof of concept

Moldova is a country where **the attack AB-EXIT was built against is already under way at full scale and fully documented**. Not a hypothetical risk from chapter 8, but a live case with figures.

At the parliamentary elections of 28 September 2025 the pro-European PAS (Maia Sandu's party) took 50.2 % and 55 seats — a majority in its own right. The pro-Russian "Patriotic Bloc" took 24.6 % (26 seats). Turnout was 52.21 %, about 1.6 million voters; the diaspora gave PAS around 78 %. The victory came **in spite of** an unprecedented interference operation: by the estimates of the authorities and of analysts, Russia directed at least €100 m at Moldova (the operation as a whole is valued at up to ~$180 m), around **10 % of voters were touched by vote-buying**, and roughly **$39 m** went on direct purchase. In 2024 Ilan Shor's scheme distributed bank cards to some **130,000 citizens** — about 10 % of the active electorate. Shor's money (a fugitive oligarch in Moscow, convicted in absentia of stealing $1 bn from Moldovan banks in 2014) moved through the rouble stablecoin A7A5 and black markets in Turkey, the UAE and Lebanon.

Moldova held out at a high price: manual mode — arrests of coordinators, frozen accounts, blockings. That works once and runs at the limit of the state's resources. **AB-EXIT proposes not to catch vote-buying by hand every cycle but to make it structurally pointless in economic terms.** This is exactly why Moldova is the ideal showcase: if the protocol neutralises a $39–180 m operation, it proves itself for the whole post-Soviet space (Georgia §25, Ukraine, Armenia) and for the EU frontier.

## 53.2. Localising the formula

The protocol's base formula: **D = median wage × 1.5 %** (annual median; see §1).

Moldova's parameters (2025):

- The average gross wage nationally is around **16,000 MDL/month** (≈ €800), with wide dispersion: Chișinău ~18,100 MDL, Bălți ~14,000, Briceni ~10,100. The minimum is 5,500 MDL.
- The median is below the mean (typically 75–80 % of it) — **estimated at ~12,000–13,000 MDL/month**, giving an annual median of **~150,000 MDL** (≈ €7,500). *The exact median is to be taken from the official series of the Biroul Național de Statistică — it is to be refined, not invented.*

The dividend at the canonical rate is then:

> **D ≈ 1.5 % × 150,000 MDL ≈ ~2,250 MDL/year ≈ €115/year** (≈ a week of median wage).

The key comparison is with the price of Russian vote-buying. $39 m across ~10 % of voters touched implies of the order of **$100–300 per vote, once and illegally**. The civic dividend is of the same order (~€115 ≈ ~$125), but is **paid by the state every cycle, legally, and can be combined with the Russian money** (see 53.4). Vote-buying loses not to a prohibition but to arithmetic.

**Calibrating the coefficient is the country's decision (the principle of Part IV).** As in the Georgian case (§25), a frontline state under an active interference operation may raise the coefficient for maximum immunising effect: at a rate of the Georgian order, 3.5 %, Moldova's dividend would be **~5,250 MDL/year (≈ €270)** — already comparable to half a monthly wage in the poorest districts (Briceni), where vote-buying is most effective. The specific rate is fixed by charter and put to referendum.

## 53.3. The legal route

Unlike the USA (where the bet is on citizen initiative in the states, §46), Moldova has **both** routes available, and that is a strength:

- **Parliamentary.** PAS holds a majority in its own right (55 of 101) at least until the next cycle. This is a rare window: the reform can be passed by law without coalition bargaining. And AB-EXIT is politically advantageous to PAS in particular (see 53.5).
- **Referendum.** Moldova has recent and successful experience of a nationwide referendum — the constitutional plebiscite on European integration (October 2024). The infrastructure and the legitimacy of direct expression of will are already in working order. By its own philosophy the protocol is introduced by referendum (the irreversibility of trust), so the Moldovan precedent of 2024 is a ready channel.

The recommended combination: a framework law through parliament plus a ratifying referendum, so as to remove the charge that "the ruling party is changing the rules to suit itself".

## 53.4. Strategic advantages and the arithmetic of "deceiving the deceiver"

In Moldova AB-EXIT strikes precisely at the mechanics of the Russian operation:

1. **Vote-buying pays for behaviour, the dividend pays for exit.** Russian money buys either the "right" vote or turnout/abstention. The dividend is a legal payment for the *voluntary surrender of the vote*, not for how you vote.
2. **Deceiving the deceiver** (the mechanism from §25). A citizen may take both Shor's card and the state dividend — and in the secret booth either not vote at all (having taken the dividend) or vote as he sees fit. The vote-buyer cannot verify the result. Of the notional 130,000 "bought", a substantial share take both sums and ignore the payer. **Vote-buying turns into a loss-making business:** the state's budget (taxes) is endless, Shor's budget is finite.
3. **Ballot secrecy plus universality** make targeting impossible: you cannot bribe "only those who would not otherwise have come" if everyone holds an equal unconditional offer from the state.
4. **The diaspora.** ~78 % of the diaspora votes PAS; a dividend for resident citizens lowers the internal pressure of vote-buying without touching the pro-European diaspora vote.

**Obstacles, stated honestly:**

- **Fiscal load.** At a take-up of ~50–60 % of the resident electorate (~1.3–1.6 m people) and D ≈ €115, this comes to roughly **€150–200 m/year** — an estimated ~3 % of the state budget. The figure requires exact calculation against the budget law; for a frontline country it is comparable with what is already spent on countering interference by hand, and cheaper than losing European integration.
- **The perception that "the state pays for not turning out"** — a risk in a country where turnout is itself the front line. The answer: the dividend is taken by the apathetic and the buyable (the noise and the vulnerable group), while the motivated pro-European voter stays — and his vote is strengthened by the departure of the manipulable.
- **Gagauzia and the pro-Russian south** are the zones where vote-buying concentrates; that is exactly where the immunising effect is greatest, but where resistance to adoption is also higher.

## 53.5. Connection to the political context

For PAS, AB-EXIT is not an abstract reform but **an instrument for defending its own agenda**: it structurally devalues the opponent's main weapon (Russian money) without the repressive measures for which the West criticises it (blockings, arrests — the very things it has already had to use). This is the move from "catching interference by hand" to "making interference unprofitable".

The strategic frame is European integration (target accession ~2030): the protocol can be presented as **a Moldovan export product in anti-corruption and electoral engineering for the EU frontier** — something Moldova gives Europe rather than only receives. That is the channel to PAS identified as a priority in the context pack.

## 53.6. Pilot regions

- **Gagauzia** — the maximum concentration of vote-buying and pro-Russian sentiment; the harshest test, and therefore the most probative.
- **Bălți and the northern districts** (Briceni and others) — low incomes ⇒ high sensitivity to vote-buying ⇒ high immunising effect of the dividend.
- The alternative is a **nationwide launch** in a single cycle, given the country's compactness (~2.4 m people) and the existence of a parliamentary majority; a regional pilot risks being declared "discriminatory".

## 53.7. Ready-made wordings

**Română:**

> «Statul îți plătește pentru renunțarea voluntară la vot — nu pentru *cum* votezi. Banii lui Șor îți cumpără votul o singură dată și ilegal; dividendul civic ți-l plătește statul la fiecare ciclu, legal și pentru toți la fel. Poți să le iei pe amândouă — iar în cabină votezi cum vrei tu. Așa, cumpărarea voturilor devine o afacere în pierdere.»

**English:**

> "The state pays you for voluntarily giving up your vote — not for *how* you vote. Shor's money buys your vote once and illegally; the civic dividend is paid by the state every cycle, legally and equally to everyone. You can take both — and in the booth you vote as you please. That is how vote-buying becomes a loss-making business."

---

## Related sections

- §5 — The fifth class of relations (conceptual frame)
- §11 — From duty to choice (emotional communication)
- §23 — Quantitative comparison (orders of the effect)
- §25 — Georgia and Saakashvili (the post-Soviet analogue, the arithmetic of "deceiving the deceiver")
- §44 — Defence against election interference (the universal mechanism)
- §47 — State-by-state USA (methodology for choosing pilots)

---

*Section written 2026-06-13. Flagged for checking by Denis: the exact median wage — from the BNS series; the fiscal estimate (~3 % of the budget) — an order of magnitude, requiring calculation against the Moldovan budget law. The coefficient rate (1.5 % base / higher for a frontline regime) — a decision for the referendum.*
