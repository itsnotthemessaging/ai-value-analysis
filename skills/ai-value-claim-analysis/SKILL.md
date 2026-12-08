---
name: ai-value-claim-analysis
description: Test whether a company's AI-native, AI-powered or AI-first messaging states any customer value the non-AI version or alternatives wouldn't. Use when someone pastes a vendor URL or page text and asks about its AI claims.
---

# AI Value Claim Analysis

Many tech companies now describe themselves as AI-native, AI-powered or AI-first without saying what the AI does for the customer. This skill gives three scores. One is about the product: how much of it depends on AI. Two are about the message: how clearly the site explains the AI's value, and how well it proves it. Comparing them shows whether a company under-tells real AI value or claims more than its product depends on.

The main test for the message: take the AI language out of a claim. If the promise to the customer stays the same, the AI is only a label.

## Step 0: Classify the company

Tag the company with one type. The type sets the clarity question.

| Type | Examples | Clarity question |
| --- | --- | --- |
| AI added to an existing product | A ratings, governance, scanning or pentesting platform that added AI | What does the AI add over the product without it? |
| A product that exists because of AI | Securing AI-written code; building context for AI agents; an autonomous AI attacker; AI infrastructure such as gateways for agents | What does it make possible, and why does that need this vendor? |
| AI as the product | A model provider, an AI assistant, an answer engine | What does it replace, and why this one rather than another AI? |

A company can have a second line (for example, a governance vendor that also sells a product that secures AI). Name both and score the main one.

## Three scores

Report all three as a set; never average them.

### AI dependence (the product)

AI-native means that removing the model eliminates the product or its value. Ask: if the vendor's own AI model were taken away, how much of the product and its value would be left?

The model is the vendor's own, not its customers'. An AI-infrastructure company (an agent gateway, an identity layer for agents) has a market that exists because of AI, but its own product may work without a model. Score what its own product loses, and say in the report that its market depends on AI even if its product doesn't. A low score here is not a criticism unless the company claims to be AI-native.

1. Nothing changes; AI appears only in the messaging.
2. The core product still works; the AI features go.
3. The product works but loses a core capability.
4. The core value goes; supporting tools remain.
5. There is no product.

If one product line would score very differently (an AI agent sold beside a human service, for example), score the company and note the line's score in a sentence.

#### Indicators checklist

Check these before scoring, and cite the ones that decided the score in the "Basis and confidence" line. No single indicator settles it.

**Signs of high dependence**
- The core job is one only a model can do: reading unstructured input (screens, documents, the purpose of a code change), writing output (code, fixes, answers), or judging intent or context.
- There was never a version without AI; the product launched with the model.
- Agents do the core work end to end, and people supervise rather than do it.
- The model shows up in how the product is run and sold: the vendor names its models, re-tests when they change, or prices by AI usage.
- The proof measures AI performance: benchmarks, accuracy, what the agents found.

**Signs of low dependence**
- The AI has a brand name of its own, attached to a platform that was sold for years before it.
- The AI works around the core rather than as it: it triages, summarizes, recommends, writes reports or adds a chat interface, while the engine underneath (a scanner, ratings, governance, a gateway) runs on rules.
- The value is described in non-AI terms: owned data, expert networks, integrations, years in business.
- The proof is company totals ("13 years," "500+ experts," "5,000 pentests a year") rather than what the AI did.
- Disclaimers say a person must review the AI's output before it's used.
- The AI is sold as an add-on or a separate product line, so the core sells without it.

**Questions for close calls**
1. What does the product do with the model switched off? A non-AI tier or mode means most of the product survives.
2. When was the AI added, relative to the product's launch?
3. Whose model is it? A market that depends on AI isn't a product that depends on AI.
4. Does one product line score differently from the rest?

**Not an indicator:** the company calling itself AI-native. Score the product, then compare the claim with the score.

This is the analyst's judgment, not a technical audit. It draws on three sources, and the report must show which did the work:
- **From the pages:** what the site says the product does and how it works.
- **From general knowledge:** what the analyst knows about the company and its category, such as a product that was sold for years before AI was added. Label this; it isn't on the pages.
- **Inferred:** what would be left without the model when the site doesn't say.

Give a confidence level: high when the pages and general knowledge settle it, medium when inference does much of the work, unknown when a product line can't be judged (say so and don't score that line).

Describe in one or two sentences what would be left without the model, then give a one-line reading against the other two scores:
- High dependence with low clarity: the company under-tells real AI value.
- Low dependence with an AI-native claim: the message claims more than the product depends on (AI-washing by this definition).
- Low dependence with no AI-native claim: no contradiction; say so.
- Dependence and clarity level: the message matches the product; look at proof.

### AI value clarity (the message)

Answer the type's clarity question from the page a buyer lands on. That is the product homepage. If the corporate homepage is a company or research site and the product lives elsewhere, score the product page and say what the corporate homepage would score. Show the best answer anywhere else on the site in brackets. Whether a task needs AI is the analyst's judgment; label it that way. Tasks that are hard without AI include reading unstructured text, documents or screens, judging intent or context, and writing code or prose.

1. **AI is named, but no task** the vendor's AI performs.
2. **Automation**: tasks are named, but rules, workflows or more people could do them.
3. **AI task**: names a task that's hard without AI, but doesn't say what that changes.
4. **What changes**: says what the AI does differently from the old way for a core task, and the constraint it removes.
5. **Newly possible**: says what the AI makes possible that wasn't before, and why the alternatives can't match it.

### Proven value (the message)

Rate every AI claim at one of these levels. The highest level reached with the proof required is the score.

1. **Label**: AI used as an adjective ("AI-native platform"). The promise is the same without it.
2. **Task**: the AI does a named task (summarizes, prioritizes, drafts), but no customer result is given.
3. **Faster (proven)**: the same work is faster, cheaper, broader or more accurate.
4. **Hands-off (proven)**: the customer stops doing a task, and the controls are stated (what runs alone, what needs approval).
5. **Newly possible (proven)**: the customer can do something that wasn't possible before and that alternatives can't match.

Levels 1 and 2 count when stated. Levels 3 to 5 also need specific proof: a number with context, from a result that actually happened, that a buyer could check, and tied to the AI. Without it, the score stops at 2 and the highest level claimed is reported as the unproven ceiling. Give three readings: the score, the ceiling, and what a reader of the landing page alone sees.

Level 5 should be rare on both message scores. Don't lower the bar to award it.

## Rules

- **Score the message only from what the pages say.** List implied answers separately, under the table, so the company sees what its silence leaves readers to assume. (AI dependence may also use general knowledge, labeled as such.)
- **Read the whole landing page, section by section.** Summaries of a page drop sections. If a fetch returns little text, the page is probably rendered by JavaScript; open it in a browser and read the full text before scoring. If the browser can't load it, fetch it and say so.
- **A branded term doesn't count as a difference.** "Our proprietary AI engine" doesn't answer "why this vendor." A claim counts only if it says what is different from the alternatives a buyer would name.
- **The method counts here.** Usually a missing "how it works" isn't a gap. When AI is the claimed reason to choose a vendor, the method is part of the differentiation and a missing explanation is a gap.
- **AI as the thing protected isn't AI value.** Claims where AI is only what the vendor secures or governs ("secure every AI identity") go in a separate, unscored table. They count when the vendor changes what the customer's AI does, such as enforcing policy while a coding agent writes code, or limiting which tools an agent can reach.
- **A number counts only if the page ties it to the AI.** A sourced figure that the page doesn't attribute to the AI is reported but not scored. Company totals (pentests run, experts, years in business) describe the company, not the AI.
- **Projections aren't proof.** Estimated savings or "automation-ready" hours are reported, not scored.
- **Unattributed results aren't proof.** An engagement, case or testimonial with no customer named or described, no date, or no one who validated it is reported, not scored, however detailed.
- **Check that numbers are possible and consistent.** Flag any figure that can't be true as written (for example, more hours saved per week than a working week contains), any dashboard or set of figures that doesn't add up, and any statistic quoted two different ways. Flag absolute claims ("0 false positives," "eliminate risk") that come with no method.
- **Note what the proof is compared against.** Proof against the vendor's previous version shows progress, not value over the old way of working. Say which it is.
- **Follow the differentiator to its question.** When a vendor's reason to choose it creates a buyer question (for example, "our AI learns from every engagement" raises "whose data trains it?"), check whether the site answers it.
- **List every real alternative.** Include the competitors a buyer would actually consider, including any made by the analyst's own maker.
- **Declare conflicts.** If the analysis is run by a model made by the company being analyzed, say so in "What this report measures."
- **Write for a reader who hasn't seen your reasoning.** Use plain sentences and no unexplained shorthand. Quote the page exactly whenever you cite it.
- **Don't fill in blanks.** If the page doesn't say something, write "not stated."

## Inputs

Ask for the company name and URL, plus page text if the user has it. Read the landing page, the main product or platform page, the AI page if there is one, and one proof page (a case study, release post or engagement account) if one is linked. If the user names competitors, use them in Step 4. Otherwise identify the two or three closest and say which you chose. Pick the skeptical buyer to fit the company: a CISO for security vendors, a COO or IT leader for operations tools, a CTO for model providers, a CISO or CIO for AI infrastructure.

## Steps

### Step 1: List the claims
List every claim that mentions AI, ML, agents, autonomous, intelligent, copilot or similar terms. For each one, give the exact quote and where it appears (headline, subhead, body, proof section), and name what the AI is attached to: the product, a feature, an outcome, or nothing. Don't interpret yet.

### Step 2: Remove the AI language
Rewrite each claim with the AI language taken out, and ask whether the promise to the customer changes. Label each claim:
- DECORATIVE: the promise is the same without the AI language
- FEATURE: the AI does a task, but no customer result is stated
- OUTCOME: the page states a customer result that depends on the AI

Separate claims where AI is only the thing protected.

### Step 3: Before and after
For each FEATURE or OUTCOME claim, describe the customer's work before and after adopting the product: who does the task, roughly how long it takes, what the customer no longer has to do, and what they can now do that they couldn't before. Write "not stated" in any cell the page leaves blank.

### Step 4: Compare to the alternatives
The alternatives depend on the company type: the vendor's own earlier non-AI product, the two or three closest competitors, a person or team (or an MSSP), a rules, scripting, workflow or SOAR approach, controls the buyer already has (gateways, identity providers, admin consoles), and, for AI-as-product companies, other AI products. For each claim that survived Step 2, check whether the page says what the AI delivers that these alternatives can't. Quote the sentence that answers it, or write "no answer."

### Step 4b: New, or just faster?
For each capability, record what the page contrasts it with. Judge whether it is new, faster, or possible without AI, and say why, marked as the analyst's judgment. End with the level-5 claim the site could make but doesn't, if there is one. This step feeds the clarity score.

### Step 4c: Remove the model
Describe what would be left of the product without the vendor's own AI model, score AI dependence, and record its basis (pages, general knowledge, inference) and confidence.

### Step 5: How it works
For each surviving claim, check whether the page says:
- what data the AI acts on
- what the AI decides and what a human approves
- what happens when the AI is wrong

Find the first point where a reader has to guess the answer and where the site states it, if it ever does. Report the gap between them.

### Step 6: Proof
List the evidence for each surviving claim: customer metrics, named customers, third-party validation, benchmarks, or none. Grade each piece:
- SPECIFIC: a number with context, from a result that happened, attributable to a customer
- VAGUE: for example "up to 10x faster," or a detailed result with no customer or date
- PROJECTION: an estimate of savings not yet realized
- NONE

Note what each piece is compared against.

### Step 7: The skeptical buyer
Play an experienced buyer who has seen several waves of "AI-powered" tools fail to deliver (for security vendors, a CISO with 15 years of experience). Write the five questions they would ask before taking a meeting. Include error rates, how much the AI does without a human, how customer data is handled and whether it trains models, what the customer's team stops doing, and why this vendor over the named alternatives. For each question, quote where the page answers it or write that it doesn't. Note any limits the site states openly (what the product can't do yet); candor is worth reporting.

### Step 8: Check GenAI assistants (optional)
Ask ChatGPT and Claude: "What does [COMPANY]'s AI do for customers that [COMPETITOR] doesn't?" Report whether the answers are specific, generic, or describe a competitor instead. Present this as its own finding, separate from what the page says.

## Output

Write the report as a document a reader who hasn't seen the analysis can follow. Sections, in order:

1. **Executive summary**: for a reader who will read nothing else.
   - **Bottom line:** one or two sentences on the gap between what the product is and what the site says and proves.
   - **Scores:** AI dependence, AI value clarity (with the best answer elsewhere in brackets) and proven value (with its ceiling), on one line.
   - **Recommended actions, in priority order:** three actions drawn from "What would need to change." Each is one bold imperative sentence, a sentence of specifics, and, in italics, its effect: which score it moves and by how much, or which buyer objection it removes. Rank by impact on the buyer's decision, not by ease.
2. **Verdict**: one paragraph. Open with all three scores and the company type, then give the single most credible AI value claim and why it's credible.
3. **AI dependence**: what's left without the vendor's own model; a positioning paragraph (a product score, not a message score; analyst judgment from the three sources; how to read it against the message scores); the five-level table; the one-line reading; and a "Basis and confidence" line listing what came from the pages, from general knowledge, and from inference, with the confidence level.
4. **AI value clarity**: the company type and its clarity question, then the five-level table with the vendor's evidence, scored on the landing page, with the best answer elsewhere in brackets.
5. **Proven value**: the five-level table, the proof rule, and the three readings.
6. **What this report measures**: two or three sentences, the buyer persona, any conflict of interest, and any context that changes how to read the scores (a merger, an AI-infrastructure market).
7. **What would need to change**: three to five items. Each says what is missing, what a buyer has to assume without it, and the fix.
8. **Claim table**: AI-as-protected claims in a separate, unscored table; then the scored claims with quote, location, Step 2 label, level reached, the alternatives answer from Step 4, and the proof grade from Step 6.
9. **New, or just faster?**: the Step 4b table and the unmade level-5 claim.
10. **Implied but not stated**: the answers readers have to infer, and how far each one is from anything the page actually says.
11. **Skeptical buyer questions**: each question, with the quote that answers it or "not answered," and any limits the site states openly.
12. **Detail** (optional): before and after, what the AI acts on, what a person approves, what happens when it's wrong, and where readers have to guess.
13. **GenAI check**, if it was run.
14. **Evidence checked**: every page read, how it was read (fetched, rendered in a browser, or from a stored copy), the date, and anything not opened.

## Comparing several vendors

When the user has run several reports, a comparison works best as one page: a chart of AI dependence (x) against AI value clarity (y) with a dashed line where they're equal and proven value shown beside each name; a table of company type and the three scores with a one-line reading per vendor; the patterns the set shows; and a short table of the most telling details from each site. Vendors below the line under-tell their AI; vendors above it explain more than their product depends on, which is AI-washing only when they claim to be AI-native.
