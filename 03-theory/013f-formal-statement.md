# A Formal Statement: Five Theorems and Three Assumptions

> Plain-text copy of https://docs.ab-exit.com/en/03-theory/013f-formal-statement/ · build 2026-12-24 09:30 UTC · commit 3e15c84 · all chapters: https://docs.ab-exit.com/raw/en/index.md
>
> **The rule, exactly.** Before an election each citizen chooses: to vote — or to take a payment and not vote in that election. The payment is a percentage of the median income, set by referendum; there is no fixed sum. One ballot is one vote, with no multiplier in the count; the vote is amplified only in that each ballot's share grows as others step out. The budget pays under law; a candidate never pays. Only a referendum of all citizens — simple majority, no quorum — introduces, changes or repeals the rule.
>
> The protocol has been introduced nowhere and no pilot has been run: shares, turnout and outcome figures in the chapters are estimates, and the protocol promises nobody an election victory. If a chapter says otherwise, [Exact Answers](/01-introduction/001d-exact-answers.md) and [the Charter](/08-implementation/048m-charter.md) are correct. For a candidate: [ten questions and ten steps](/08-implementation/048n-underdog-questions.md). For a citizen, a mayor, a finance officer, a donor, a journalist, a scholar, a lawyer: [answers by role](/01-introduction/001e-by-role.md). Everything in force in one file: [llms-full.txt](https://docs.ab-exit.com/llms-full.txt).

**Chapter:** 03 — Theoretical Foundations (paired with §13)
**File:** 03_013f · v1 · 30 September 2026 (session 29.09.26)
**Source:** the architect's question "how is it to be proved?" on a row of the 006b table: "Vickrey and Myerson have a proven theorem; we have a statement in words". Closes gap 2 of the roadmap (006b §5) in the part that can be closed without a referee.

---

## 1. What exactly is to be proved

§13 calls the protocol *incentive-compatible*. In Myerson that is a property of a mechanism with **messages**: the agent reports his type, and the truth is the best reply. In the protocol nobody reports anything: a person makes a choice, and the type shows in the act. That is a different class — a self-selection mechanism — and what needs proving is not the revelation principle but four statements, each simpler and each rigorous.

## 1b. The predecessor: the theorem of profitable abstention

The nearest proven result is Feddersen and Pesendorfer, "The Swing Voter's Curse" (American Economic Review, 1996). A voter who does not know which of two candidates is better affects the outcome only when the others are split evenly; but then his random vote cancels, with probability one half, the vote of someone who knew. So it pays him to abstain and hand the decision to the informed — even at zero cost of going to the polls — and the outcome is better than under universal voting. The departure of the uninformed improves the decision: for them it is a theorem, not an assumption.

What they lack. In life their equilibrium does not arrive: the uninformed vote anyway — a person does not consider himself uninformed, and he is brought in. The theorem says it pays him to stay home, but he does not feel that gain; the protocol makes it tangible — as money on the account. And the protocol's criterion is different and wider: their voter leaves because he does not know; ours because he has no horizon (§2, the definition of the stake). Knowledge enters the stake as one component, not as a condition: a person may know and have no horizon — then he leaves; he may have a horizon and not know — then he stays and, having stayed, finds out (BJPS: the mobilised acquire information when participation is worth it). Theorems 2–4 are their result carried over from being informed to willingness to pay, and supplied with the price at which it is realised. The architect's refinement (11 November 2026): among those who leave there is also one who leaves exactly by their criterion — not for want of a horizon, but because he consciously does not take on deciding what he does not understand and trusts those who do — "the deferring" ([1h](/01-introduction/001h-glossary.md), [006 §15.7](/02-history/006-2500-years.md)). With Feddersen and Pesendorfer this equilibrium does not arrive because the abstention of the uninformed is indistinguishable from apathy and costs nothing; under the rule it arrives because exit is a paid and recorded act.

## 2. The setting

*Note of 02.10.2026. The unit of the stake is corrected in §3b: read "v·w − c" and "v* = (D + c)(1 − β)". The forms with N below are the first version.*

There are N citizens. Each knows privately:

- *v* — the stake: everything for which he is willing to forgo the payment in this cycle, in money — influence on the outcome, taxes that threaten him or are promised to him, the wish to be among the voters. The motive does not matter; the willingness to pay does (040l §3); in substance it is the future a person takes into account: for whoever "later" does not exist the stake is small and he takes the sum; whoever has a horizon does not. The architect: "that is exactly why he takes the money at the election; and if there is a horizon, he does not" (019g §8). The button is a test of the horizon by an act;
- *c* — the cost of taking part: time, travel, studying the question. For simplicity it is the same for all; a personal *c* makes the threshold personal and changes none of the theorems.

The mechanism offers three actions. **A** — a vote; its weight is *w* = 1/(1 − β), where β is the share who took the sum. **B** — the sum *D*. **Nothing** — zero.

The utility of A: *v·w/N − c*. The utility of B: *D*. That is the whole model.

## 3. Five theorems

**Theorem 1 — the dominated void.** With *D* > 0 the action "nothing" is worse than B for every type.

*Proof.* *D* > 0 for any *v* and *c*. ∎

This is the rigorous form of the main fork in 001c §3: free abstention stops being a choice.

**Theorem 2 — existence and uniqueness of equilibrium.** There is exactly one exit share β\* at which nobody wants to change his action.

*Proof.* A person chooses A if *v·w/N − c* > *D*, that is *v* > *v\**(β) = *N(D + c)*(1 − β). Let *F* be the continuous distribution function of stakes. The exit share must satisfy β = *G*(β), where *G*(β) = *F*(*N(D + c)*(1 − β)). *G* is continuous, maps [0, 1] into [0, 1] and is non-increasing in β, because the threshold falls as β rises. The function *h*(β) = *G*(β) − β is continuous, strictly decreasing, *h*(0) ≥ 0, *h*(1) ≤ 0. By the intermediate value theorem a root exists; by strict monotonicity it is the only one. ∎

This is the thermostat (13.9) as a fixed point: the more have left, the dearer the vote, the more return. The point is an equilibrium of flow, not of rest: from cycle to cycle the distribution of stakes changes and β\* moves with it (055c §6.3b: "there is no equilibrium, the system keeps moving" — true of the trajectory; the theorem speaks of each single cycle).

**The second level — the architect's move (December 2026).** "And here there is a second level: whoever wants to take the money always knows how much his vote weighs, and that is not a constant either". The payment *D* is constant within a cycle, while the vote a person gives up grows dearer with everyone who leaves: the share of one ballot is 1/(*N* − *M*). The first takers give up a cheap vote, the late ones a dear one.

| Share who have already taken the payment, β | Share of one ballot relative to the initial one, 1/(1 − β) | Stake threshold *v\** relative to the initial one, 1 − β |
|---|---|---|
| 0 % | 1 | 1 |
| 30 % | 1.4 | 0.7 |
| 50 % | 2 | 0.5 |
| 70 % | 3.3 | 0.3 |

This is the same threshold formula from the proof: *v\**(β) = *N(D + c)*(1 − β). When half have taken the payment, staying pays for people with half the stake: the mechanism brakes itself at the level of one person, and that is why the equilibrium is single. There is no multiplier in the count: one ballot is one vote. And the choice is made at a known price: the counter ([048m art. 9](/08-implementation/048m-charter.md)) shows every day how many people have left, so everyone sees how much his vote weighs now. Today nobody knows this before an election: staying home is decided blind and for nothing ([048f §4f](/08-implementation/048f-double-entry-elections.md)).

**Theorem 3 — sorting by a single quantity.** In equilibrium those and only those vote whose *v* > *v\**(β\*). The exit share rises with *D*, but more slowly than it would without the feedback.

*Proof.* The first part is the definition of the threshold. The second: as *D* rises, *G* shifts upward at every β, the root of *h* shifts right, so dβ\*/d*D* > 0. The rise of β\* raises *w* and thereby lowers the threshold, damping part of the effect; the direct effect *F′·N*(1 − β) is divided by 1 + *F′·N(D + c)* > 1. ∎

Neither income nor stated motive nor education enters the threshold — only the stake. This is the architect's position of 26.09.2026 ("the exit rate is counted by the personal stake in the outcome") as a lemma, and the damping is the line "the effect fades, the cost does not" of 055c §6.3b.

**Theorem 4 — a floor on the price of a vote.** For a person for whom going to the polls is not worthwhile by itself (*v·w/N* ≤ *c*) to vote to order, he must be paid no less than *D*.

*Proof.* A bought vote yields *b + v·w/N − c*; refusing the deal yields *D*. The deal pays if *b* ≥ *D + c − v·w/N*. With *v·w/N* ≤ *c* the right-hand side is no less than *D*; for a person with no stake (*v* = 0) it equals *D + c*. ∎

The dividend is a lower bound on the market price of a bought vote (019d). Pre-election handouts (029.4b) are *b*, and they were above *D*: the buyer paid by this theorem without knowing it.

**Theorem 5 — the group-size threshold.** Let a group of *N* members receive on winning a collective benefit *B*, shared equally, and vote as a bloc with a chance π of deciding the outcome. A member stays to vote if *(B/N)·w·π* > *D + c*, that is, if *N* < *N\** = *B·w·π/(D + c)*. Groups above the threshold dissolve into individuals, each of whom takes the sum; groups below it hold.

*Proof.* Directly from the comparison of utilities in §2 with the personal stake *v* replaced by the share of the collective benefit *B/N* multiplied by π. ∎

Two corollaries. First: the big machines dissolve first — in a union of a hundred thousand each member's share is negligible, the gain accrues to all regardless of his vote, while the sum is his alone (015c §7b, Olson's reversal). Second: the threshold falls as *D* rises — the higher the percentage, the more groups dissolve. A boundary of the theorem, not its price: a small group with a large share and a high π — a parish in a district of five hundred — remains, as it remains today; the protocol has nothing to do with it, and the others receive the sum and the right to return next cycle (015c §7b: "if the rest are content, what is bad about it"). And the small group has a problem of its own — it is small: in isolation it cannot build a factory or a large store, and in a large city it is insignificant; it can capture only what is not worth capturing. Fanatics are a problem of society in general, not of elections and not of the protocol.

## 3b. Correction of 01.10.2026: the unit in which the stake is measured

The cold-reader audit (040m) found an error of units in the setting of §2. The stake *v* is defined as a person's willingness to pay for taking part, that is, it is already a personal quantity; yet in the utility it is written as *v·w/N*, as if it were a total gain divided by the number of voters. Written that way, the threshold *v\** = *N(D + c)*(1 − β) for a million voters and a payment of seven hundred runs to hundreds of millions, and the model predicts that almost nobody votes.

This is the well-known paradox of voting: on the calculation "my vote will decide the outcome" nobody would vote today either, without any payment — and yet people vote. So people value taking part not through the chance of deciding the outcome, and it is that valuation which must be counted.

**The corrected form.** *v* is how much a person is willing to pay for his vote at ordinary weight; *w* = 1/(1 − β) is by how much the share of one vote has grown. The utility of A: *v·w − c*. Then:

- the threshold: *v\**(β) = *(D + c)*(1 − β);
- Theorem 2: β = *F*(*(D + c)*(1 − β)), the proof is the same;
- Theorem 3: the direct effect *F′*·(1 − β) is divided by 1 + *F′*·*(D + c)*;
- Theorem 4: *b* ≥ *D + c − v·w*;
- Theorem 5 does not change: there *N* is the size of the group and *B/N* the member's share of the common gain.

An example: *D + c* = 700, half have exited — the threshold is 350. The one who stays values his vote, at ordinary weight, above 350.

**A third assumption missing from §4.** The form *v·w* supposes that a person values his vote in proportion to its share. If the value grows more weakly, the thermostat's feedback is weaker but its sign is the same. This too is for the economist.

**Correction to Theorem 1.** After the decision of 30.09.2026 one who chose nothing keeps the vote and may receive the payment later at a discount (048k §3, the twelfth decision; 048m, Article 6). So "nothing" is no longer dominated: it is an option — to wait until polling day and decide — and its price is the discount of 20–30 %. Theorem 1 holds for the first version, in which "nothing" gave zero.

## 4. Assumptions (the third is in §3b)

The theorems hold under two conditions, and their place is in the statement, like zero transaction costs in Coase.

**Assumption 1 — an impulse is not a stake.** The model sorts by *v*. The claim "the apathetic and the impulsive leave" requires that the impulsive and the frightened have no stake in the outcome, only an induced state. This is an empirical condition, not a theorem; the evidence is Brexit 49 % against 69 % (001b §3) and "I am fine, the country is not" in the KAS survey (055c §6.2).

**Assumption 2 — money is worth the same to everyone.** In §2 the utility of money is linear. To a poor person a rouble is dearer; the repository's simulator accounts for this with a hyperbola over the remainder (055c §6.3b). In the rigorous model *v* is replaced by *v/u′(m)* — the stake in the person's own money — and theorems 2–4 survive that replacement.

## 4b. Rules rather than discretion: a map onto Kydland and Prescott

Kydland and Prescott (1977) showed that a power deciding afresh each period loses to a power bound by a rule, even if it is clever and well-meaning — because people foresee the temptation to depart from the promise, and the promise stops working. They have three parts; the protocol has all three and two more.

| In Kydland and Prescott | In the protocol |
|---|---|
| The temptation to depart once people have believed | the pre-election handout, the promise without a price (029.4b, 029.10) |
| A rule that cannot be changed in the current period | the formula in the law; the percentage only by referendum and no more than once per cycle (048k §3) |
| An observable quantity | the median and the number on everyone's account |
| **Memory** — for them rational expectations, that is, people who remember and calculate; in life 47 % of promises unkept without consequences (029.10) | **built into the rule:** the number on the account with its trend and the comparison with the neighbours (049) remembers for the voter; the audit is not the power's report on itself but a sum it cannot rewrite. The architect: "a promise is disbelieved only if the voters do not remember it; after AB-EXIT the number remembers — that is the disease 'before': with antibiotics in every pharmacy there is no sepsis from a scratch". And a second, active memory: "the active also simply remember the words, listen to the underdogs at the next election and review the past campaigns — they can, and it interests them, because they paid 700 dollars for it; this is a film they will watch to the end, and very attentively". The price of the vote is the price of attention: a free vote is not worth remembering, one bought by forgoing the sum is (§1b: those mobilised by an incentive acquire information themselves) |
| **Punishment** — for them external, through expectations | built in: depart — inflation a cycle later — the median down — the payment down for the very clientele (039), and the vote of the deceived weighs three times more |

The gain from tying one's hands, in their sense, is the list of policies impossible today not for lack of willing politicians but because they cannot be believed: pension reform (burdening the present for the unborn), opening construction (the owners decide), reducing debt (the voter does not care). All three become possible not because a good politician arrives but because a voter with a horizon can be trusted and a number cannot be lied to. The illustration is 023c §7: Australia's rent tax (discretion) was rewritten in six weeks and repealed in four years; a payment by formula (a rule) is repealed only by a majority voting against its own money, 7–12 % for rollback (048g).

**Long projects survive a change of power, and the names remain.** The architect: "a new power will close the projects that are really not needed, and will carry on and try to finish the good ones; the average tenure of a power is 2×4 — eight years, and that is enough for 95 % of important and even long projects; and if the new power took a project over from the old one, that is 2×4 + 2×4 — sixteen years, and the new power will most likely finish the important project and take all the glory. The remembering voter will cover with shame the name of the power that made the inflation and under which the payment was small, and everyone will know it." Today a successor closes the predecessor's work on principle, because finishing it hands the glory to whoever began, and the voter does not remember who began. After the protocol the number counts the result, not the authorship: finished — the median and the payment rose under him, the glory is his; closed a good one — they did not rise, and that is visible; closed a useless one — a budget line was freed, and that too is visible. Finishing pays better than breaking. And the payment comes with a history — under whom it rose, under whom it fell: a public ledger of governments by name that cannot be rewritten; shame and glory acquire an address. This is also the boundary of discretion: the budget and the projects remain with the power, because discretion is now judged by result and by name.

## 5. The task for an economist

A 10–15-page note in mechanism theory: the primitives of §2; theorems 1–4 with full proofs; comparative statics in *D*, *c* and the shape of *F*; the extension to assumption 2; a check against the simulator (`simulation/referendum-lab/model.mjs` — a logit version of the same model). A referee should be given not "we are incentive-compatible" but "here is the fixed point, here are the conditions, refute them".

## 5b. Remarks of a cold referee, 02.10.2026

An independent AI reader in the role of a political economist read this chapter as a referee would (040m §5g). This is not an economist's review; the remarks are recorded as a list of work for one.

1. **The notation of the first version remains in the text.** §2 and the statement of the fourth theorem carry "v·w/N" and "N(D + c)(1 − β)"; the corrected "v·w − c" and "v* = (D + c)(1 − β)" are in §3b. The proof of the fourth theorem has not been rewritten for the new unit.
2. **The fifth theorem is not reconciled with §3b.** Its condition contains the probability of being decisive, while the corrected utility does not: the value of a vote as a share and its value as influence on the outcome are mixed. Besides, a bloc is treated as one player, though each member can take the payment and rely on the rest.
3. **The first theorem** holds for the first version, in which "nothing" gave zero; after the decision of 30.09.2026 it is not a statement about the rule in force (§3b).
4. **"Neither income nor … enters the threshold"** in the third theorem is true only under the second assumption. Without it the stake is divided by the value of money, and income enters.
5. **The distribution of stakes is taken as independent of the payment.** But the payment is paid for by a tax, and the tax is part of the stake.
6. **The letter N** denotes both the number of voters and the size of a group.
7. **What is absent:** a different value of money and a distribution of incomes; a welfare criterion; the game at the referendum on introduction; candidates and outcomes.
8. **Literature absent here:** models of costly turnout (Ledyard, 1984; Palfrey and Rosenthal, 1983 and 1985; Börgers, 2004), quadratic voting (Lalley and Weyl), ethical voting (Feddersen and Sandroni, 2006), vote-buying (Dekel, Jackson and Wolinsky). Named by the referee; the assistant has not checked them against sources.

The referee's conclusion: the uniqueness of the equilibrium and the comparative statics are proved correctly and are elementary; the substantive questions are points 4, 5 and 7.

## 5c. A remark from the DeepSeek audit, December 2026: uncertainty and the weight of a vote

*For the economist who will build the model; for the public this is not an argument.*

A person does not know exactly how many people will take the payment, and compares *D* not with the share of a ballot at a known exit share β but with its expectation. The share 1/(1 − β) is convex in β, so by Jensen's inequality E[1/(1 − β)] > 1/(1 − E[β]): uncertainty raises the expected weight of a vote and shifts the choice towards A. To second order the correction is σ²/(1 − β)², where σ is the spread of expectations about the share of takers.

| Expected share of takers, β | σ = 10 pp | σ = 20 pp |
|---|---|---|
| 30 % | +2 % | +8 % |
| 50 % | +4 % | +16 % |
| 70 % | +11 % | +44 % |

What follows. Uncertainty works as an additional brake on exit, not as a source of collapse: it acts in the same direction as the negative feedback of theorem 2. It is strongest in the first cycle, when there is no history; as the window proceeds the counter ([048m art. 9](/08-implementation/048m-charter.md)) removes it, and the correction fades. The bottom-right cell is beyond the accuracy of the approximation: only the direction holds there. The remark is the model's; the check and the table are the assistant's. 🟡

## 6. Weak point

Uniqueness in theorem 2 rests on the threshold depending on β only through the weight of the vote. If people's stakes depend on how many others have left — herding, "everyone is taking it, so will I" — the map stops being monotone, and there may be several equilibria. This is the first thing a referee will check, and the model has no answer to it: a measurement in a pilot is needed. 🟡

---

**Related:** §13 (game theory, mechanism design) · 13.9 (the thermostat) · 013c (the referendum game) · 013d (Bayes) · 001c §3 (the main fork) · 019d (the market price of a vote) · 029.4b (the autocrat already pays) · 055c §6.3b (the simulator's formula) · 006b (the roadmap, gap 2)
