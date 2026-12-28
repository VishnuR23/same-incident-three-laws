# Same incident, three laws

California, New York and the EU now require companies to report some AI incidents. This project asks four AI models which incidents must be reported, first with the legal text in front of them and then from memory.

**Paper:** [paper/same_incident_three_laws.pdf](paper/same_incident_three_laws.pdf)

![Main result](figures/fig1_disagreement.png)

- **With the text, models are steady.** California and New York use almost the same definition, and models gave the two the same answer about as often as they repeat themselves.
- **From memory, they are not.** Two models disagreed on 22% of California questions and 38% of New York ones. The two GPT models called up to half of clearly non-reportable incidents reportable.
- **The deadlines were still right.** Every US deadline quoted from memory was correct, so checking the deadline tells you little about the rest.

Limits: 32 invented incidents and short extracts from each law. This measures agreement and not legal accuracy. No lawyer has checked anything, and nothing here is legal advice.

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
