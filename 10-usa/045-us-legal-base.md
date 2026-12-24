# 45. The Legal Base for Launch in the USA: What the Third Round of Adversarial Testing Added

> Plain-text copy of https://docs.ab-exit.com/en/10-usa/045-us-legal-base/ · build 2026-12-24 09:30 UTC · commit 3e15c84 · all chapters: https://docs.ab-exit.com/raw/en/index.md
>
> **The rule, exactly.** Before an election each citizen chooses: to vote — or to take a payment and not vote in that election. The payment is a percentage of the median income, set by referendum; there is no fixed sum. One ballot is one vote, with no multiplier in the count; the vote is amplified only in that each ballot's share grows as others step out. The budget pays under law; a candidate never pays. Only a referendum of all citizens — simple majority, no quorum — introduces, changes or repeals the rule.
>
> The protocol has been introduced nowhere and no pilot has been run: shares, turnout and outcome figures in the chapters are estimates, and the protocol promises nobody an election victory. If a chapter says otherwise, [Exact Answers](/01-introduction/001d-exact-answers.md) and [the Charter](/08-implementation/048m-charter.md) are correct. For a candidate: [ten questions and ten steps](/08-implementation/048n-underdog-questions.md). For a citizen, a mayor, a finance officer, a donor, a journalist, a scholar, a lawyer: [answers by role](/01-introduction/001e-by-role.md). Everything in force in one file: [llms-full.txt](https://docs.ab-exit.com/llms-full.txt).

**Chapter:** 09
**File version:** v1
**Date:** 2026-06-11
**Source:** v6.53 §68, §69

---

*How to read this chapter (note of 02.10.2026). The text contains wording that is easy to misread: sums and formulas with coefficients are worked examples: the size of the payment is set as a percentage of the median income approved by referendum. The exact-answers sheet 1d and the charter 048m are in force.*

### 68.1. Why this section

In the stress test of the pilot plan through adversarial evaluation by Gemini (round 3) concrete legal facts were obtained that narrow and refine the launch route. The section records confirmed objective data (statutes, precedents, figures) and separately — the methodological limits of LLM evaluation of unprecedented strategic questions.

### 68.2. The map of states: where a citizen initiative passes without being blocked

In 26 US states a citizen ballot initiative is permitted. Of these, suitable for an AB-EXIT initiative are those where substantive pre-election review is prohibited:

**Pass (one can collect signatures and go to the ballot; challenge only post-election):**

- **Oregon** — Foster v. Clark (1990): courts cannot remove an initiative from the ballot on constitutional grounds; review is procedural only.
- **California** — AFL v. Eu (1984): pre-election review is prohibited except for cases "invalid on its face" procedurally.
- **Colorado** — the Title Board checks only the "single subject" rule (state Constitution, art. V § 1).
- **Washington, Arizona** — a similar regime.

**Block before signature collection (unsuitable for AB-EXIT):**

- **Massachusetts** — the state Attorney General is obliged to block an initiative if it violates basic rights (Mass. Const. Amend. Art. 48).
- **Florida** — the state Supreme Court reviews the text of the initiative before the vote.
- **Arkansas** — strict substantive review.

### 68.3. Precedents of changing election law through citizen initiative

Citizen initiatives have successfully changed structural electoral laws:

- **Florida Amendment 4 (2018)** — restored voting rights to 1.4 million people convicted of felonies, radically changing the status of the "electoral felon" in the state.
- **Colorado Amendment 27 (2002)** — contribution limits.
- **South Dakota IM 22 (2016)** — a radical revision of bribery/lobbying laws (later repealed by the legislature).
- **North Dakota Measure 1 (2018)** — transparency reforms.

**Important:** there are no precedents, as of 2026, of the direct *legalisation* of what was previously considered election bribery. But structural change of the criminal framework of elections through initiative is routine, not an anomaly.

### 68.4. The death of Form B: legislative mandamus

The alternative form — "a citizen initiative obliges the legislature to hold hearings / create a commission / put an advisory question" — is legally void in most states. It violates the separation of powers (legislative mandamus) — a statute cannot order the legislative branch what to do. Courts (including Oregon and California) immediately strike such provisions.

The exception: Illinois allows non-binding advisory questions through citizen petitions. In the other states an advisory question can be put only by the legislature itself.

**Conclusion:** Form A (direct amendment of the vote-bribery statute through citizen initiative) is the only realistic path. Form B will not survive in court.

### 68.5. Preemption: 10307(c) and the real scope

If a state initiative is adopted, federal 52 U.S.C. 10307(c) preempts state law in any election where a federal candidate is on the ballot (President, Senate, House). The basis — the Supremacy Clause (Constitution, art. VI) and the Elections Clause (art. I, § 4).

Consequence: even after successful adoption in Oregon, AB-EXIT works legally **only** in purely off-year state and local elections (odd years), where there is no federal office. In mixed elections the mechanism is blocked by federal law.

This is a narrowing of the scope, not its cancellation. Local and state self-government remains a legal testing ground.

### 68.6. The precedent U.S. Term Limits v. Thornton (1995)

The citizens of Arkansas through Amendment 73 introduced term limits for their senators and congressmen in Washington. The US Supreme Court struck it down: a state cannot change federal electoral rules.

**What happened to the initiators:** nothing criminal. They lost in court but gained significant political capital and national attention. Writing an unconstitutional law is not a crime.

This is an important precedent for AB-EXIT: even if a state initiative passes and is struck down by a federal court, the initiators are not prosecuted — they get a springboard of attention, exactly by the logic of section 62 (annulment as a springboard).

### 68.7. Oregon: operational specifics

- **Signature threshold**: 117,173 (6 % of ~1.93 million votes in the 2022 gubernatorial election).
- **Geographic quota**: none. Unlike Colorado or Nevada, Oregon has no strict distribution by county — everything can be collected in Portland.
- **Share of valid signatures**: the standard is 70–75 %. To guarantee 117k valid, a minimum of 160,000 raw must be collected.
- **Submission deadline**: early July 2026 (for the November 2026 ballot).

This makes Oregon operationally the most convenient of the suitable states. Concentrating collection in one city sharply reduces cost and logistics.

### 68.8. Precedents of anchor funding (the model works)

The hypothesis "one donor with a historical motive covers 70–80 % of a state initiative's budget" is not theoretical; it has worked repeatedly:

- **Tim Draper** — $5+ million of personal funds into the "Six Californias" initiative (splitting the state).
- **Sean Parker** — ~$8 million as anchor donor of Prop 64 (marijuana legalisation in California).
- **Kent Thiry (ex-CEO of DaVita)** — millions of dollars single-handedly into open-primaries and anti-gerrymandering initiatives in Colorado.

The profile has been found repeatedly: an entrepreneur/billionaire with a post-career pull towards political experiment, choosing a non-partisan measure for a historical trace. Finding one such anchor for AB-EXIT is a realistic task, not a utopia.

### 68.9. Real operational risks (absent from the original plan)

The third round revealed three tactical threats important for budgeting and preparation:

**Battle for Ballot Title.** The official title and short description (Summary) on the ballot in Oregon are written by the state Attorney General. A hostile wording ("Legalizes paying citizens to refrain from voting") can kill the initiative, because a significant share of voters read only the title. Requires a budget reserve for a court dispute with the AG in the state Supreme Court BEFORE the main phase of signature collection.

Counter-mechanics (sections 62–63): a hostile wording itself works as media fuel — "the AG protects the system from your right to choose" — but only if the project has a media machine to deploy the narrative. Without one, a hostile title lands unanswered.

**A poison pill from the legislature.** The state legislature, seeing signature collection grow, may urgently put on the same ballot its own counter-measure (a Referred Constitutional Amendment) banning any payments for refusing to vote. Creates the chaos of two mutually exclusive measures.

Counter-mechanics: the poison pill publicly makes the legislature the opponent of a popular initiative. This is an exposing move, not a neutral one — but it requires the media machine's readiness to convert it into the narrative "they're against you".

**Blockers against signature collectors.** Unions and the party establishment may hire people to physically accompany signature collectors with loudspeakers ("They want to steal your elections with billionaires' money!"). This cuts the collection speed 3–4 times and raises the cost of one signature from ~$10 to ~$40. Without a budget reserve collection stops.

All three risks are removed by sufficient anchor funding and a media machine prepared in advance, but they cannot be ignored.

### 68.10. A methodological observation: the limits of LLM adversarial evaluation

Over three rounds of evaluation a stable pattern of limitation of the LLM evaluator on strategic questions for unprecedented situations was revealed:

The LLM evaluator is STRONG on legal analysis (statutes, precedents, figures — objective facts with verifiable sources). In Zone A of the third round real new data were obtained that were not in the document and that narrow/refine the route.

The LLM evaluator is WEAK on strategic forecasts of unprecedented situations. Even with the explicit instruction "flag the speculative, give no categorical numbers", the LLM produces confident estimates, projecting the past (crypto-mayors, off-year demographics, standard ballot initiatives) onto a class of situation that has no analogues. This is a structural, not a prompt, limitation.

**Practical conclusion:** for checking legal feasibility the LLM evaluator is useful and worth using. For checking strategic chances it gives a false sense of precision — better to hand strategy to people with real expertise in political campaigns than to believe an LLM number derived from unsuitable precedents.

This is not a reproach to the tool — it is a clarification of its domain of applicability. Apply it where it is strong; do not trust it where it is structurally weak.

### 68.11. Summary: the launch route after the third round

The clean legal route (on firm ground):

1. Form A — a citizen-initiated statute narrowing Oregon's vote-bribery statute.
2. Oregon — the optimal state (no content review, no geographic quota, a concrete threshold of 117k signatures).
3. Signature submission deadline — early July 2026 for the November 2026 ballot.
4. Budget — a hybrid: an anchor donor of $3–5M + a mass base; the model is empirically confirmed (Draper, Parker, Thiry).
5. Scope after adoption — only off-year state/local elections (odd years); federal elections are blocked by 10307(c) until federal law changes.
6. A risk reserve — for the battle for ballot title and blockers (a 4× rise in the cost of a signature).

This is not "an easy path" and not "a guarantee". It is a concrete route with known obstacles and empirically confirmed precedents at every step.

---

---

### 69.1. Purpose of the section

The section combines two related questions: which opponents' attacks will realistically be voiced against AB-EXIT, and why each of them does not work on the substance of the mechanism (and often turns into its advertisement). In parallel — empirical proof that the motive "a billionaire against the system for the people" is not theoretical but tested by history: the people remember and love such rich men for centuries. This removes the fear of attack No. 2 and justifies the realism of the anchor-funding model (section 68.8).

### 69.2. Four attacks by opponents (by the adversarial evaluation's analysis)

**Attack 1 — "A modern poll tax".** ACLU/NAACP logic: $780 has different marginal utility for the poor and the rich; the poor man is "compelled by need". Slogan: "They want to bring back the times when only the rich voted."

**Attack 2 — "A conspiracy of outsider billionaires".** Pointing at the anchor donor: "Why is a billionaire spending millions on our laws? He wants to buy the state." The attack rests on the hidden question "what does he get".

**Attack 3 — "An insult to memory and civic duty".** An emotional blow through the historical struggle for the vote (King, the suffragettes, Black Americans for the right to vote). Slogan: "Spitting on the graves of those who died for this vote."

**Attack 4 — "Wasting taxes on idlers".** A blow at the working middle class: "Your taxes will go to those who don't care about the state and didn't even make it to the polling station."

### 69.3. Why each attack structurally fails on AB-EXIT

**Attack 1 — a reverse blow. A tax = when something is TAKEN from you. AB-EXIT = when you are PAID EXTRA.** These are opposite structures. The attack works only for 10 seconds, until the association is explained. Counter-narrative: "A tax takes. Here you are paid extra, and the right stays entirely. Who is against you having a choice?" This question puts the attacker in the position of defender of the status quo, where the poor man has nothing. This is section 63 in action: the hypocrisy of sacredness is exposed; protection turns out to be deprivation.

**Attack 2 — turned from a vulnerability into an asset.** The attack rests on the hidden question "what will the billionaire get". For AB-EXIT there is no answer: the donor receives no benefits, contracts, party power, dividends. He receives only a place in the textbooks. When it turns out there is no self-interested motive — the attack crumbles into sympathy. "The sucker spends his own money on us" is a compliment, not an accusation. The people have historically loved the rich man who went against the system without benefit to himself (see 69.4). Counter-narrative: "One man gave money so that you would have a right to choose. Name a single deal of a billionaire with the state in which he gets nothing except that you get a choice. This is the first such deal in history."

**Attack 3 — King himself supported the AB-EXIT logic.** AB-EXIT deprives nobody of the right to vote — those for whom the vote is sacred keep voting, and their vote becomes weightier. Counter-narrative: "King fought so that everyone would have a choice. I propose to widen the choice, not narrow it. Who takes the choice away from King's people — I, who add an option, or you, who leave one?" Plus direct continuity: King supported a guaranteed income — AB-EXIT is in the same tradition, but without losers (section 65).

**Attack 4 — a false premise about the source of the money.** The dividend is funded not from the working man's taxes but from the anchor donor and/or eliminated corruption (section 59). The active working man in AB-EXIT is not a donor but the recipient of a strengthened vote (section 65). The attack tries to make him a donor, which he is not. Counter-narrative: "The money is not from your taxes. As a working person you receive not a bill to pay but a strengthened vote — for the first time your opinion will weigh more than that of an apathetic neighbour. Who is against you finally meaning something at elections?"

### 69.4. Empirics: the rich whom the people loved and remember

The idea that a billionaire with a motive of historical primacy can fund AB-EXIT without loss of reputation is not a hypothesis. History gives a stable pattern: the rich who went against the system without personal benefit remain in popular memory as heroes, not manipulators. Four confirmed cases of different scale and epoch.

**Andrew Carnegie (1835–1919).** A steel magnate, one of the richest people in the world. For $60M built 1,689 public libraries in the USA (2,509 worldwide in total). Among the people in his lifetime — "the Patron Saint of Libraries". His own formula: "the man who dies rich dies in disgrace". A self-taught immigrant, as a child worked 12-hour days, read in someone else's private library — and turned that trauma into infrastructure used to this day. A century after his death Carnegie in popular memory is not "a cruel magnate" but "the man who gave America libraries".

**MacKenzie Scott (b. 1970).** $26.3 billion given away since 2019; in 2025 alone — $7.1 billion to almost 200 organisations. As a matter of principle WITHOUT CONDITIONS, without her name on buildings, without formal applications. Gives to those traditional donors ignore — small NGOs, historically Black universities, women's and racially marginalised groups. Her words: "de-emphasize privileged voices like my own, and cede focus to others". The style — trust, speed, unobtrusiveness. Popular love is not for the scale but precisely for the style: "no strings", respect for the recipient. A contemporary example that the method works in our time, not only in Carnegie's era.

**Chuck Feeney (1931–2023).** Co-founder of Duty Free Shoppers, a billionaire. Gave away $8 billion ANONYMOUSLY — for decades nobody knew. Forbes called him "the James Bond of philanthropy". Lived modestly himself: kept $2 million for retirement (gave away 375,000 % more than he kept), wore a $10 watch. At Cornell he is called "the third founder of the university". Cornell renamed its central street in his honour — Feeney Way — in his lifetime, on his 90th birthday. A case of subtle popular love: he was loved precisely for the absence of self-promotion, for pride without vanity.

**Julius Rosenwald (1862–1932).** The direct benchmark of the thesis "a rich man against the system for the people". President of Sears Roebuck, a German-Jewish immigrant; in the Jim Crow era (1917–1932) built almost 5,000 schools for Black children across the segregated South of the USA. By 1932 a THIRD of all Black children in the South studied in "Rosenwald schools". This was a direct movement AGAINST the racist system, where states spent 3–7 times more on a white pupil than on a Black one. Among its graduates — John Lewis, Medgar Evers, Maya Angelou — three figures of American history. A century later: US senators in 2024 petition for a national monument in Rosenwald's honour. A quotation from an elderly pupil of a Rosenwald school: "Education has always been the key to success. Julius Rosenwald gave us that key."

Rosenwald is the strongest example precisely for the AB-EXIT narrative. He went against the DOMINANT system of his time (Jim Crow), without personal benefit, and is remembered with love a century later. This is not "a billionaire bought influence" — it is "a billionaire stood up for those who had nothing". The AB-EXIT donor repeats this pattern: he stands up for the burned and the apathetic, who have no tool, against a system that ignores them.

### 69.5. What the pattern shows

The four cases are spread across epochs (the 19th century, the Jim Crow era, post-war America, our days). They differ in mode of action (openly, anonymously, against the system, without conditions). One thing unites them: each gave big money without personal benefit and without party self-interest, and each received popular memory and love out of proportion to his action.

This empirically confirms three theses:

First: the motive of pride / historical primacy really moves the rich to large spending without self-interested return. This is not a theoretical motive — it works regularly.

Second: the attack "the billionaire bought it" does not work against such a donor. None of the four is perceived by the people as "having bought influence", though the sums and scales were colossal. The structural absence of a self-interested motive neutralises the attack.

Third: historically such donors stay in memory LONGER than ordinary politicians. Carnegie is remembered for libraries, not for strikes and steel wars. Rosenwald is remembered for schools, not for Sears. Pride as a motive pays off in the very result for which it is launched — a historical trace that turns out more durable than ordinary fame.

### 69.6. Application to AB-EXIT

An anchor donor for AB-EXIT falls into this tradition on all structural parameters: — gives big money (section 68.8: $5–10M by the precedents of Draper, Parker, Thiry); — receives no personal benefit (AB-EXIT is party-neutral; it brings no benefits, contracts, power); — goes against the DOMINANT system (the two-party machine, which resists for exactly that reason); — invests for the expansion of others' rights, not his own; — receives in return only a potential historical trace.

This is EXACTLY the profile of Carnegie, Scott, Feeney, Rosenwald — with one addition: the AB-EXIT donor is the first to change the MECHANISM of democracy itself, not merely to build infrastructure or give away money. This is potentially a larger historical trace than any of the four. Which, for a proud motive, is additional fuel.

Conclusion: attack No. 2 is not merely repelled. It is structurally impossible against an AB-EXIT donor, who falls into a century-old tradition of popularly loved rich men going against the system. The people will not call him "the one who bought". The people will call him — in time — "the one who gave us the right". This is a slow, durable, earned reputation that only a few buy, and at that price.

---
