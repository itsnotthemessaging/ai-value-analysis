# AI Value Claim Analysis: Prompts

Use these in order with any AI assistant that can read web pages. Start by giving it the company's URL, or paste the text of its homepage, main product page, AI page and one case study.

Replace `[COMPANY]` and `[URL]` throughout.

---

## Prompt 1: Read the site and classify the company

```
Read [URL] in full, section by section: the homepage, the main product or
platform page, any page about the company's AI, and one case study or proof
page. If the homepage returns little text, it may be rendered by JavaScript;
say so and ask me to paste it.

Then classify [COMPANY] as one of:
- AI added to an existing product
- A product that exists because of AI
- AI as the product

Explain the classification in one sentence.
```

## Prompt 2: List the AI claims

```
List every claim that mentions AI, ML, agents, agentic, autonomous,
intelligent, copilot or similar terms. For each one, give the exact quote,
where it appears (headline, subhead, body, proof section), and what the AI is
attached to: the product, a feature, an outcome, or nothing.

Put claims where AI is only the thing being secured or governed in a
separate list. Don't interpret yet.
```

## Prompt 3: Remove the AI language

```
For each claim, rewrite it with the AI language removed and ask whether the
promise to the customer changes. Label each claim:
- DECORATIVE: the promise is the same without the AI language
- FEATURE: the AI does a task, but no customer result is stated
- OUTCOME: the page states a customer result that depends on the AI
Use only what the pages state. List anything you had to infer separately.
```

## Prompt 4: Compare with the alternatives

```
Name the alternatives a buyer would realistically compare [COMPANY] with:
its own earlier non-AI product, the two or three closest competitors, a
person or team doing the work, a rules or workflow tool, controls the buyer
already has, and, if AI is the product, other AI products.

For each FEATURE or OUTCOME claim, quote the sentence that says what the AI
delivers that these alternatives can't, or write "no answer." A branded term
("our proprietary AI") doesn't count.
```

## Prompt 5: New, or just faster?

```
For each AI capability, say what the page contrasts it with, then judge
whether it is new, faster, or possible without AI, and why. Mark this as your
judgment. End with the strongest "newly possible" claim the site could make
but doesn't.
```

## Prompt 6: Remove the model

```
If [COMPANY]'s own AI model were taken away, what would be left of the
product and its value? Score it:
1. Nothing changes; AI appears only in the messaging
2. The core product still works; the AI features go
3. The product works but loses a core capability
4. The core value goes; supporting tools remain
5. There is no product

Measure the vendor's own model, not its customers' AI. Check these indicators:
- High dependence: the core job needs a model (reading unstructured input,
  writing code or text, judging intent); there was never a version without
  AI; agents do the core work and people supervise; the vendor names its
  models or prices by AI usage; the proof measures AI performance.
- Low dependence: the AI is a branded add-on to an older platform; it
  triages, summarizes or reports around a rules-based engine; value is
  described as data, experts or integrations; proof is company totals; a
  person must review the AI's output; the AI is sold separately.
Ignore the company calling itself AI-native; that's a claim, not evidence.

Say which indicators decided the score, what came from the pages, what came
from general knowledge of the company, and what you inferred, and give a
confidence level: high, medium or unknown.
```

## Prompt 7: Score clarity and proof

```
AI value clarity. Using only the landing page, answer the clarity question
for this company type, and score it:
1. AI is named, but no task the vendor's AI performs
2. Tasks are named, but rules, workflows or more people could do them
3. A task that's hard without AI is named, but not what it changes
4. What the AI does differently from the old way, and the constraint it removes
5. What the AI makes newly possible, and why alternatives can't match it
Give the best answer anywhere else on the site in brackets.

Proven value. Rate the claims: 1 Label, 2 Task, 3 Faster (proven),
4 Hands-off (proven), 5 Newly possible (proven). Levels 3 to 5 need a number
with context, from a real result, that a buyer could check, and tied to the
AI. Projections, unattributed results, company totals and figures not tied to
the AI don't count. Flag any figure that's impossible, inconsistent, or quoted
two different ways, and any absolute claim with no method.

Give three readings: the score, the highest level claimed, and what a reader
of the landing page alone sees.
```

## Prompt 8: The skeptical buyer

```
You are an experienced buyer who has seen several waves of "AI-powered"
tools fail to deliver. (For a security vendor, a CISO with 15 years of
experience.) Write the five questions you'd ask before taking a meeting.
Include error rates, what the AI does without a person approving it, how
customer data is handled and whether it trains models, what your team stops
doing, and why this vendor over the alternatives.

For each, quote where the site answers it, or write "not answered." If the
vendor's main differentiator raises a question of its own (for example, "our
AI learns from every engagement" raises "whose data trains it?"), include it.
Note any limits the site states openly.
```

## Prompt 9: Write the report

```
Write a standalone report on [COMPANY] for a reader who hasn't seen this
analysis. Use plain sentences and quote the site exactly. Sections:

1. Executive summary: a one- or two-sentence bottom line, the three scores on
   one line, and three recommended actions in priority order. Each action is
   a bold imperative sentence, a sentence of specifics, and the score it would
   move or the buyer objection it would remove. Rank by impact on the buyer's
   decision, not by ease.
2. Verdict: one paragraph opening with all three scores and the company type,
   then the most credible AI claim and why.
3. AI dependence: what's left without the model, the reading against the
   other scores, and the basis and confidence.
4. AI value clarity: the company type, its question, and the scored table.
5. Proven value: the scored table and the three readings.
6. What would need to change: three to five items, each with what's missing,
   what a buyer has to assume, and the fix.
7. Claim table.
8. New, or just faster?
9. Implied but not stated.
10. Skeptical buyer questions.
11. Evidence checked: every page read, the date, and anything not opened.
```
