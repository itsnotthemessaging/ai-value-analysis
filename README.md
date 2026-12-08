# AI Value Claim Analysis

Many companies now call themselves AI-native, AI-powered or AI-first without saying what the AI does for the customer. This method tests whether a company's website explains and proves the value of its AI, and whether the product actually depends on AI as much as the message implies.

It works as a Claude skill or as a set of prompts you can paste into any AI assistant.

## What it produces

A standalone report on one company with three scores, each out of 5:

| Score | About | Question it answers |
| --- | --- | --- |
| **AI dependence** | The product | If the vendor's own AI model were taken away, how much of the product and its value would be left? |
| **AI value clarity** | The message | Does the page a buyer lands on say what the AI does that couldn't be done, or is much harder, without it? |
| **Proven value** | The message | How far do the AI claims get, from a label to a named task to faster work, hands-off work or something newly possible, and is that backed by a real, checkable result? |

The scores are read side by side, never averaged:

- **High dependence, low clarity:** the company under-tells real AI value.
- **Low dependence, AI-native claim:** the message claims more than the product depends on.
- **Low dependence, no AI-native claim:** no contradiction. The company added AI to an existing product and says so.

Each report opens with an executive summary: the bottom line, the three scores, and three recommended actions in priority order, each with the score it would move. The rest of the report covers what would need to change, a claim-by-claim table, which capabilities are new and which are just faster, what readers have to infer, and the five questions a skeptical buyer would ask, with the site's answers or the lack of them.

## The scales

**AI dependence (without the vendor's own model)**

1. Nothing changes; AI appears only in the messaging
2. The core product still works; the AI features go
3. The product works but loses a core capability
4. The core value goes; supporting tools remain
5. There is no product

**AI value clarity (scored on the landing page)**

1. AI is named, but no task the vendor's AI performs
2. Tasks are named, but rules, workflows or more people could do them
3. A task that's hard without AI is named, but not what it changes
4. What the AI does differently from the old way, and the constraint it removes
5. What the AI makes newly possible, and why alternatives can't match it

**Proven value**

1. Label
2. Task
3. Faster (proven)
4. Hands-off (proven)
5. Newly possible (proven)

Levels 3 to 5 need specific proof: a number with context, from a result that actually happened, that a buyer could check, and tied to the AI. Projections, unattributed results, company totals and figures the page doesn't tie to the AI are reported but not scored.

## Company types

The clarity question changes with the kind of company:

| Type | Clarity question |
| --- | --- |
| AI added to an existing product | What does the AI add over the product without it? |
| A product that exists because of AI | What does it make possible, and why does that need this vendor? |
| AI as the product | What does it replace, and why this one rather than another AI? |

## Using it with Claude

1. Download `ai-value-claim-analysis.skill` from this repo, or copy the `skills/ai-value-claim-analysis` folder.
2. Add it as a skill in Claude, if your plan and organization allow custom skills.
3. Ask: "Run the AI value claim analysis for example.com."

Claude reads the site's landing page, product page, AI page and a proof page, then writes the report.

## Using it with any AI assistant

Paste the prompts in [PROMPTS.md](PROMPTS.md) one at a time, after giving the assistant the company's URL or page text. The skill file in `skills/` has the full rules if you want the assistant to follow them exactly.

## Limits

- **The message scores use only what the site says.** A company can have a strong product and a weak website. That gap is what the method is built to find.
- **AI dependence is the analyst's judgment, not a technical audit.** The skill includes a checklist of indicators (what job the AI does, whether a pre-AI version exists, how the AI is sold, what the proof measures), and each report lists what came from the pages, what came from general knowledge of the company, and what was inferred, with a confidence level.
- **Sites change.** Each report records the date the pages were read.
- **Disclose conflicts.** If the analysis is run by a model made by the company being analyzed, the report should say so.
