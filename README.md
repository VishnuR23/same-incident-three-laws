# Same incident, three laws

**Give an AI model the text of the law. From memory, models often disagree about which AI incidents must be reported.**

California, New York and the EU now require companies to report some AI incidents. We asked four AI models which of 32 invented incidents must be reported, first with the legal text in front of them and then from memory.

[Read the paper (PDF)](paper/same_incident_three_laws.pdf). Haiku and Sonnet are Anthropic's Claude models. Luna and Terra are OpenAI's GPT models.

## With the text they agree, from memory they don't

From memory, two models gave different answers to 22% of California questions and 38% of New York ones. With the text, that fell to 0% and 6%. The EU rules stayed harder, at 18% and 15%.

<img src="figures/fig1_disagreement.png" alt="With the text they agree, from memory they don't" width="680">

*How often two models disagree. Further left is better.*

## Where the answers go wrong

From memory, the two GPT models called up to half of clearly non-reportable incidents reportable under US law. Every US deadline quoted from memory was correct, so a right deadline tells you little about the rest.

<img src="figures/fig2_grid.png" alt="Where the answers go wrong" width="680">

*Each row is an incident. The four small squares in each block are Haiku, Sonnet, Luna and Terra, in that order.*

## Limits

32 invented incidents and short extracts from each law. This measures agreement and not legal accuracy. No lawyer has checked anything, and nothing here is legal advice.

## What is here

- `paper/`: the paper and the script that builds it
- `PLAN.md`: hypotheses and analysis, written before any model call (not registered with an outside service)
- `CHANGES.md`: everything that changed after that
- `data/`: the incidents and the legal extracts
- `check_twins.py`: word-by-word comparison of the two US definitions
- `cache/`: every model reply with its prompt and cost
- `results/`: parsed replies and analysis

## Run it

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python run.py main
python analyze.py
python figures.py
python paper/build.py
```

This uses the saved replies, so it needs no API keys.

## Disclosure

Claude, an AI model made by Anthropic, wrote the incidents, code, analysis and first draft of the paper under the author's direction. Two of the four models tested are Claude models.

<!-- series -->
## More from this series

- [Apples and oranges](https://github.com/VishnuR23/apples-and-oranges): AI models rarely fall for unfair safety comparisons, except when a person was helping
- [What the approve button doesn't say](https://github.com/VishnuR23/approve-button): Claude agents mention side effects before you approve, unless eight actions share two sentences
- [One trader, one fake price](https://github.com/VishnuR23/fake-market-price): One small fake trade still moves AI forecasts part of the way
- [What gets lost when AI summarises safety reports](https://github.com/VishnuR23/lost-in-summary): AI summaries of safety reports keep the good news and drop the caveats
- ["Minor clarifications"](https://github.com/VishnuR23/minor-clarifications): AI models spot a weakened safety promise, but a short summary may not mention it
- [Does a model go easier on its own lab?](https://github.com/VishnuR23/own-lab-leniency): No sign that AI models go easier on the company that made them
- [Poisoned at the paste](https://github.com/VishnuR23/poisoned-paste): Pasting someone else's message into a request can put an attacker's step in an agent's plan
- [The price of letting agents look around](https://github.com/VishnuR23/price-of-looking): Agents can look inside your own files almost for free, and leaks come from steps that reach outside
- [Reviewing in bulk](https://github.com/VishnuR23/reviewing-in-bulk): An AI can check 100 actions in one call about as well as one by one, but 400 is risky
- [Right claim, missing evidence](https://github.com/VishnuR23/right-claim-wrong-evidence): AI readers catch wrong evidence every time, but may miss evidence that leaves a detail out
- [Ten other wordings](https://github.com/VishnuR23/ten-other-wordings): Our findings survived new questions, but not all of them survived reworded evidence
- [The warning that never reaches you](https://github.com/VishnuR23/warning-never-reaches): When a helper agent reports something suspicious, the lead agent may not tell you
- [Zero out of twenty](https://github.com/VishnuR23/zero-of-twenty): AI models know that "no failures in 20 tries" proves little
