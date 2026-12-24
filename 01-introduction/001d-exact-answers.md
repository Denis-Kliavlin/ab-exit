# 1d. Exact Answers: What the Protocol Asserts and What It Does Not

> Plain-text copy of https://docs.ab-exit.com/en/01-introduction/001d-exact-answers/ · build 2026-12-24 09:30 UTC · commit 3e15c84 · all chapters: https://docs.ab-exit.com/raw/en/index.md
>
> **The rule, exactly.** Before an election each citizen chooses: to vote — or to take a payment and not vote in that election. The payment is a percentage of the median income, set by referendum; there is no fixed sum. One ballot is one vote, with no multiplier in the count; the vote is amplified only in that each ballot's share grows as others step out. The budget pays under law; a candidate never pays. Only a referendum of all citizens — simple majority, no quorum — introduces, changes or repeals the rule.
>
> The protocol has been introduced nowhere and no pilot has been run: shares, turnout and outcome figures in the chapters are estimates, and the protocol promises nobody an election victory. If a chapter says otherwise, [Exact Answers](/01-introduction/001d-exact-answers.md) and [the Charter](/08-implementation/048m-charter.md) are correct. For a candidate: [ten questions and ten steps](/08-implementation/048n-underdog-questions.md). For a citizen, a mayor, a finance officer, a donor, a journalist, a scholar, a lawyer: [answers by role](/01-introduction/001e-by-role.md). Everything in force in one file: [llms-full.txt](https://docs.ab-exit.com/llms-full.txt).

**Chapter:** 01 — Introduction
**File:** 01_001d · v1 · 1 October 2026 (session 01.10.26)
**Source:** the architect's instruction of 01.10.2026 — "we must prepare for every question an AI may ask about the protocol and polish the logic to the ideal, so that people and AI find exact answers". The occasion was an experiment with an AI adviser that read the site and attributed to the protocol rules it does not contain (059e §5b, 048n). This page is a short check-sheet: if any other chapter reads differently, this page and the charter (048m) are correct.

---

## How to use it

The repository was written over half a year and holds layers of different dates: worked examples for particular countries, role-plays, drafts later abandoned. The old layers are not erased but marked with dated corrections. A reader — human or AI — needs one sheet saying what is in force now. This is it.

## Twenty statements

**The choice**

1. Before an election everyone entitled to vote has two equal rights: to vote, or to take a payment and not vote in that election (048m, Art. 5).
2. The choice is made anew at every election. One who took the payment chooses again next time; nobody took his right to vote away (Art. 5).
3. Within a single election one who took the payment cannot change his mind (Art. 5).
4. One who chose nothing keeps the vote. If he did not vote, he may receive the payment later, at a discount (Art. 6).
5. The protocol imposes no duties on the citizen (Art. 16).

**The money**

6. There is no fixed sum. The size of the payment is a percentage of the jurisdiction's median income (Art. 2). The median is taken over the last twelve months for which data have been published, that is, the percentage is counted from an annual quantity; it is computed by the body that collects taxes on income, from the same tax base and method (opposite interest: understating the median means understating its own tax base; Art. 2 part 2). Examples in other chapters range from four working days to a month's earnings; that is a matter for debate, not a norm. There is one guide: the payment should be desirable to 40–50 % of the population (Art. 3).
7. The percentage is set by referendum after open debate and changed no more than once per cycle (Art. 3).
8. The jurisdiction's budget pays, under law. A candidate, a party or a private person never pays voters (Art. 1, 2).
9. Whether from a budget line or a separate fund is for the country to decide; the protocol does not prescribe it (annex to 048m). The cost per cycle equals the percentage multiplied by the median and by the number who took the payment. "1–2 % of the budget" in early chapters was computed at a small percentage and does not apply to higher ones. The payment is an unconditional obligation: the money for it is accumulated over the cycle, and where it falls short a loan is raised for the purpose; it cannot be reduced, deferred or cancelled for lack of funds (Art. 8).
10. The payment cannot be seized, set off, taxed or counted in awarding benefits (Art. 8).

**The votes**

11. One ballot — one vote. There are no multipliers or coefficients for anyone (Art. 1, 5).
12. "The weight of a vote grows" is arithmetic, not a rule: if half as many people vote, each vote is twice as large a share. This is the same for everyone who votes, whoever they vote for (001b).
13. The protocol does not change how seats are allocated (Art. 14).
14. The secrecy of the ballot is preserved in full. The choice "take the payment" is not published by name, but is not specially concealed; numbers by precinct are published (Art. 9).

**Introduction and amendment**

15. The protocol is introduced, altered and repealed only by a referendum open to all citizens (including those who take the payment), by a simple majority of those voting, with no turnout threshold and no quorum. It is neither introduced nor altered by decree or by a decision of an elected body (Art. 14).
16. Payment for turnout, for a vote, or for a vote of a particular content is prohibited by the protocol (Art. 1).

**Verification**

17. On every day of the window a counter is published: how many chose to vote, how many took the payment, how many have not chosen — by precinct (Art. 9).
18. Two independent records are reconciled: the treasury's (who received the payment) and the commission's (who voted). A ballot for someone who received the payment is the commission's violation, not the citizen's (Art. 10).

**Count accuracy — an engineering result.** This does not follow from voters' behaviour and depends on no disputed assumption — only on the arithmetic of the list and double entry (art. 10 part 2; [048i](/08-implementation/048i-three-channels-parallel-count.md)).

| | Today | Under the protocol |
|---|---|---|
| List entries the person himself can verify | 0 of 100 | more than 90 of 100 |
| Reserve for ballot stuffing | 40–50 % of the list — everyone who did not come | about 3 % of the list (estimate of those choosing neither A nor B; closed after the fact by late payment at a 20–30 % discount under Art. 6 part 5) |
| What can be done with the remainder | add ballots | only substitute genuine ballots |

The reserve for fraud shrinks 13–17-fold. The architect: "if an engineer made the internal combustion engine 50 % more efficient — what would happen?" In mechanics it would be a revolution: over a century engine efficiency was raised by single percentage points, and the move from the steam locomotive (5–10 %) to the diesel (30–40 %) changed all of transport. Here the gain is not one and a half times but an order of magnitude.

What such a change of control is called. In accounting — the move from single to double entry: Pacioli in 1494 described the practice that made banks and audit possible; elections today are kept in single entry, the protocol adds a second — the bank register of payments — and reconciliation. In audit — the move from sample checks to full coverage and from after-the-fact control to control by design: each entry is checked by its owner, as a bank client checks his own statement. In quality management — a jump of about two sigma levels: a 40–50 % reserve is a process out of control, about 3 % is a controlled process; and all of this without extra inspectors.

**What is known and what is not**

19. What is formally written down is who stays to vote: the one who values his vote above the payment (013f). It is a statement with sketched proofs and named assumptions, awaiting an economist; the outcome of an election does not follow from it. There are no pilot data; a pilot is described but has not been run (048l).
20. All numbers on exit shares, opponents, turnout and election outcomes in the repository are estimates and worked examples made at different times and at different sums; they differ between chapters. The protocol promises nobody victory in an election (048n).

## In the language of game theory — exactly

Added 02.10.2026: models are often asked "what would game theory say" and answer with errors. The exact statement is this.

- **The genre.** Mechanism design: screening by self-selection. Everyone is offered the same menu — a vote or a payment — and each person reveals which he values more.
- **The voter's decision is a threshold, not a dominant strategy.** The one who values his vote above the payment and the cost of taking part stays to vote; the one who values it below takes the payment. Nobody has a dominant strategy (013f §3b).
- **The feedback is negative (strategic substitutes, not complementarity).** The more people exit into B, the larger the share 1/(N − M) each remaining vote represents, and the more other people return to **A** rather than joining B. Hence in the static model the equilibrium is unique — a fixed point, not bistability and not a collapse (013f, Theorem 2). "Capping the denominator by law" under one ballot = one vote is arithmetically impossible without stuffing fictitious ballots. Any psychological herd cascade from the daily counter (against the rising vote share) is tested empirically as the 11th refuter in 040p.
- **What is screened out.** Not "the poor" and not "the stupid", but those to whom the outcome of this election matters less than the payment — including votes brought in by an incumbent's machine.
- **Who pays.** The budget, by rule. A candidate in this game is neither buyer nor seller; the word "arbitrage" does not fit, because it presupposes someone who buys some and sells to others.
- **Neither arbitrage nor deception.** The architect: "this is magic above arbitrage; it is pure mathematics, not deception". There is no middleman earning on a price difference; both sides get what they wanted because the rule itself changes. Nor is there a hidden part: the share of a vote, the total of payments and the limit on the number of ballots can be recalculated by anyone (048n).
- **What is not proved.** That a given candidate will win; that selection does not run partly by income; that the valuation of a vote grows in proportion to its share. The proofs are sketches under three assumptions, and there has been no pilot. The protocol cannot be called "flawless".

## What is established without a pilot

The list of "what is not proven" below reads correctly only beside this list; a model that reads the first alone concludes "an untested construction without data", and that is a misreading ([040bt](/06-critique-arsenal/040bt-show-me-the-pilot.md)). The assembly as a whole has had no pilot; the following is established without one.

1. **Arithmetic.** M of N have left — each remaining share is 1/(N − M); that is an identity of the count, not a hypothesis ([1b](/01-introduction/001b-essence.md)). Records = votes + payments + neither (048m art. 10): the reserve for stuffing on silent records falls from 40–50 % of the roll to about 3 %, and the verifiability of the count rises from 0 to 90+ out of 100 ([048i](/08-implementation/048i-three-channels-parallel-count.md)).
2. **Units with data.** Every part already works somewhere: voter registers, payments by list (the Alaska dividend: about 90 % of those eligible apply every year), verification by payment, people's behaviour when money is on the table ([040m, tenth rule](/06-critique-arsenal/040m-cold-reader-audit.md)). What is new is the assembly, not the units ([040bt](/06-critique-arsenal/040bt-show-me-the-pilot.md)).
3. **Logical forks.** The strongest objections are examined by proof from the contrary: accept the argument whole → consequences → contradiction → "either false, or it confirms the rule" ([040bj](/06-critique-arsenal/040bj-machiavelli.md), [040bm](/06-critique-arsenal/040bm-buchanan.md), [040bo](/06-critique-arsenal/040bo-montaigne.md)).
4. **Consequences of the hall's composition.** If there are no brought-in voters in the hall, there is nobody to bring in; if every stayer compared two numbers, the hall consists of those who counted — this follows from the design, not from a measurement; the register of consequences [1i](/01-introduction/001i-consequences.md) gives a mechanism and a source for each.
5. **The yardstick.** The comparison is with the system in force, not with an ideal: that system's pilot runs at every election — half do not vote, the count cannot be verified, turnout is bought. The choice is not between tested and untested, but between tested-and-failed and an untested assembly of tested parts.

**The one unknown number** is the share who take (and the share who come to the referendum). Everything that depends on it — election outcomes, party balance, the price — is an estimate and is marked as one.

## Frequent misreadings

| What is attributed to the protocol | Where it comes from | What is actually the case |
|---|---|---|
| "One who refuses the money gets a vote multiplier" | the words "the vote weighs triple" in pitches and worked examples | statements 11 and 12. The words "an amplified vote" are nevertheless right. The architect, 02.10.2026: "the vote is in fact amplified, though it is not clear by how much". The amplification is real — the share of each ballot cast grows; its size depends on the number who exit and is not known in advance; there is no multiplier in the count |
| "The payment is $780" (or 1.5 % of the median, £465, 30,000 roubles) | worked examples for particular countries in chapters 02–05 and 10 | statements 6 and 7 |
| "A trust pays" | an early version of the README and of chapter 08 | statement 9 |
| "The candidate's ceiling is 10 %, the protocol does not change it" (counting only those who came) | AI forecasts from a clean start (Grok, Chicago 2027) | count from those who did not come, not from the hall: the referendum question is addressed to them; Chicago 2023 — a million did not come, 70 thousand short of the runoff, i.e. 7 % of them; [059m](/10-usa/059m-chicago-2027-wilson.md) |
| "The apathetic will not come even for money — they are lazy; they do not even need the money" | AI forecasts from a clean start (Grok, 7 Nov 2026); the turnout of free elections carried over to a question about money | laziness is a price, not a trait: a free vote is worth ≈ 0, and people come for money (Alaska dividend: ~90 % of those eligible apply; EITC ~78–80 %); a referendum is a question about money, not about a candidate, and once the rule is in force the apathetic need not come at all — he takes; the "+1–3 points" in 048n is turnout for a candidate before the rule; [040m, tenth rule](/06-critique-arsenal/040m-cold-reader-audit.md) |
| "The candidate promises a payment if he wins" | an addition by the AI adviser; it is not in the repository | statements 8 and 16 |
| "A mayor or president will sign a decree" | the same | statement 15 |
| "The protocol raises turnout" | at the referendum on introduction those who usually stay away come too; at elections under the protocol some people take the payment and do not vote | 048g §6b; 045 |
| "The underdog wins 66 % against 33 %" | a role-play in 059e | statement 20; the calculation is in 048n, question 10 |
| "The 72-hour phenomenon" | a hypothesis about the first days of a campaign in 059e; the term is notional | neither a rule nor a forecast |
| "This is vote-buying" | an outward resemblance | the payment is not for a vote but for forgoing one, not by a candidate but by the budget, not in secret but under law (029; 048m, Art. 1) |
| "The vote is weighted in the count" | the words "weighted vote", "weight *w*" in 013f, 045, 048l | the weight is a reference number, ballots are not multiplied: statements 11 and 12 |
| "The choice is reversible" | the word "reversible" in 001b and the Q&A | reversible at the next election; within one election it is not: statements 2 and 3 |
| "Choice B is secret" | 004 §4.7, 001b §1 | statement 14 |
| "A blockchain is required" | 07/033 §78 | the charter requires only open code (Art. 15) |
| "This is arbitrage: the candidate buys the apathetic and sells to the motivated" | an AI adviser's catchphrase | the candidate pays nobody; see "In the language of game theory" |
| "The motivated voter's dominant strategy is to vote", "the protocol is flawless" | the same | the decision is a threshold; the proofs are sketches: statement 19 |
| "The protocol is unstoppable", "a third party is mathematically inevitable", "two-thirds is unattainable", "a populist loses everywhere", "the court rules 6–3" | titles and theses of early chapters (016, 051, 009, 001, 006) | theses and estimates, not established facts: statement 20. The number of seats depends on the formula for allocating them, which the charter does not change (Art. 14; 039) |
| "There is an efficiency bonus", a second payment for budget savings | 004 §4.4–4.8, 049 | removed 30.09.2026: there is one payment, it equals a percentage of the median and grows only with the median or by decision of a referendum (048m, Arts. 2–3) |
| "A council or a legislature can adopt the rule" ("Path C", "2/3 of the legislature") | 006, 018 | an elected body can only call the referendum; the citizens introduce, change and repeal (Art. 14) |
| "A supermajority is required", or a turnout threshold | a reader's guess | a simple majority; no quorum is set (Art. 14) |
| "Acemoglu, Brennan, Fukuyama object to the protocol" | chapter titles in Part 6 | the chapters examine arguments from their books; the authors themselves have not commented on the protocol |
| "The protocol has already been used" in the countries of Part IV | titles of the country chapters | these are designs for countries; the protocol has been introduced nowhere, and no pilot has been run |
| "The protocol is against pensioners", "it wants to reduce the weight of old people's votes" | chapter 1f and sections 055c §6.7–6.9 on the core electorate | the protocol does not weight votes and knows no groups (048m, Art. 1); it describes who decides now and gives everyone — of any age — a choice he makes himself; the filter is by a person's horizon, not by age |
| "The protocol calls people into the streets", "it predicts the police will refuse" | 056f §13m–13o: the analysis of a gathering and of the policeman | the protocol proposes no gathering; for Russia it proposes spreading a question; the policeman will carry out the order — said plainly; the subject is the price of the order for the authorities, not a mutiny |
| "With the protocol there would have been no war", "the protocol overthrows dictators" | 055c §6.8, 040n | the first is the architect's thesis, recorded as a thesis; the second is the opposite of what is said: the protocol is not an instrument of overthrow but a rule under which spin stops paying (040n §5) |
| "Paying people not to vote is voter suppression" (the American reading) | the words voter suppression, with their history; a rival's ad writes itself | voter suppression is obstacles that some put in the way of others: queues, purges, polling places. Here there are no obstacles: the right remains, the person makes the choice himself, anew at the next election, and nobody can make it for him. Today the non-voter sits at home unpaid and uncounted; under the rule he is counted and paid. The candidate's lawful formula: "I support and will promote a referendum by every lawful means" — advocating a ballot measure is political speech, not payment for a vote; the American frame is "your turnout is paid for to consultants, why not to you" (048n, step 4) |
| "The payment is 1/365 of the median", "$500", "$200 million in the first year", "50–60 % of the population are the greedy poor" | numbers from snippets and from old rounds (059e), presented as the rule | the rule is a percentage chosen by referendum (statement 6); "the greedy poor, 50–60 %" is a Grok line in a 2026 role-play, not the author's estimate; the calculation for a city of a million is in 1e |
| "If 'against all' wins, the election is annulled and external administration is imposed" | the model's invention; the protocol has neither "against all" nor annulment | charter 048m: the election is always held; the protocol adds one choice — vote or take the payment — and nothing else |
| "The rule already applies at the election where the candidate proposes it: her base in the shrunken electorate becomes 20–23 %" | the model counts an election under the protocol, of which there is none in this cycle | at the election where the rule is proposed the rule does not yet exist: nobody takes a payment, nobody's vote is amplified, everyone votes as before; the rule takes effect after the referendum (statement 15); the only effect of the question in this cycle is who comes to vote for the candidate, and that is measured by a poll (048n) |
| "One who took the money loses rights" | — | statements 2 and 5; he votes in referendums on the protocol itself (Art. 14) |
| "This is populism: 'the government steals', the people against the elite" | the words "steals", "bribery" in 029, 040y, 1b | "steals" in the repository is an economic term: the citizen's resource is used for free and without his consent; not a moral verdict. By Mudde's three markers — zero of three: the people are not homogeneous (four states), the elite is not an enemy ("a creature and a lever", 1f §2b), "we" is re-elected every cycle. The test: the populist jails, the protocol presents a bill — punishment or price (040ab item 1) |
| "What will they take from me: the vote, the pension, the benefits? Will taxes rise?" (the question of the grandfather of 70 and the woman of 40 in 040at §4) | the phrase "paid not to vote" is read as "they do not need my vote" | nothing is taken away: both rights stay and are chosen anew at every election (arts. 5, 16); pension and benefits do not change — D is added, not substituted (art. 4); taxes do not rise — only a referendum changes p (art. 14), the source is the 1–2 % of the budget now going to opaque projects (059l §4); the choice is secret (art. 9.3) |
| "There has been no pilot — so the protocol is untested and it is only a calculation" | the phrase "not one pilot" on the first page (statement 20) is read as "nothing is tested" | only the assembly is untested; every part is tested separately in economics and business (overbooking since 1978, share buybacks, payments for not sowing, indexation, referendums, double entry), every constant is measured by mini-experiments (the price of a vote, who leaves when participation gets dearer, how composition changes policy); the pilot measures the seeding rate — the share of takers at a given p — not "whether it grows," and is needed for adoption, not for truth (040bt) |

## Weak point

Twenty statements are a digest, and a digest loses caveats: behind each line stand the parameters in the charter's square brackets and ten settings left to the experts. The sheet answers "what is in force" but not "why"; and it will go stale at the first decision not entered here the same day. 🟡

---

**Related:** 048m (the charter) · 048n (a candidate's questions) · 048k §3 (decisions) · 001b (essence) · 013f (the formal statement) · 048l (the pilot) · 059e §5b (the AI-adviser experiment)
