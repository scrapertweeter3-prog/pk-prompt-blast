# pk-prompt-blast

Prompt blast radius and retest order for LLM pipelines, as a small
Python class. Register which prompts consume which, and when one
prompt changes, get the two answers that matter: how far the change
reaches and what to retest first, closest consumers first.

The method follows the prompt-dependency-graph approach written up on
Poket Dev's engineering notes: https://www.poketdev.com

```python
from prompt_blast import PromptBlast

g = PromptBlast()
g.add_prompt("sys", ["fmt"])      # sys feeds fmt
g.add_prompt("chain", ["sys"])    # chain feeds sys

g.blast_radius("sys")   # {'fmt'}
g.retest_set("chain")   # ['sys', 'fmt']
```

Traversal is breadth-first and cycle-tolerant: a bad edge never hangs
a run, and an unknown id comes back empty instead of raising. Standard
library only, one file, no dependencies. MIT licensed, free of charge.
Maintained by Poket Dev; a sibling Elixir implementation lives in the
pastagi-ex repo on the same account.
