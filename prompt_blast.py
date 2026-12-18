"""pk-prompt-blast: prompt blast radius and retest order for LLM pipelines.

Ported from the Elixir Pastagi.Graph (pastagi-ex). Same semantics:
register which prompts consume which, then answer the two questions
that follow every prompt change - how far the change reaches (blast
radius) and what to retest first (closest consumers first).
"""

from collections import deque


class PromptBlast:
    """A graph of prompt -> the prompts that consume its output."""

    def __init__(self):
        self._feeds = {}

    def add_prompt(self, prompt_id, feeds=()):
        """Register a prompt together with the prompts that consume it.

        Every id mentioned is registered as a node, so downstream ids
        exist in the graph even before they are added themselves.
        Duplicate feeds are deduplicated.
        """
        self._feeds.setdefault(prompt_id, set())
        for downstream in feeds:
            self._feeds.setdefault(downstream, set())
            self._feeds[prompt_id].add(downstream)
        return self

    def blast_radius(self, prompt_id):
        """Every prompt transitively reachable from prompt_id, excluding
        itself. This is how far a change reaches."""
        seen = {prompt_id}
        queue = deque([prompt_id])
        while queue:
            current = queue.popleft()
            for downstream in self._feeds.get(current, ()):
                if downstream not in seen:
                    seen.add(downstream)
                    queue.append(downstream)
        seen.discard(prompt_id)
        return set(seen)

    def retest_set(self, prompt_id):
        """The prompts affected by a change to prompt_id, closest first:
        direct consumers, then their consumers. Breadth-first order,
        cycle-tolerant, unknown ids return an empty list."""
        seen = {prompt_id}
        order = []
        queue = deque([prompt_id])
        while queue:
            current = queue.popleft()
            for downstream in self._feeds.get(current, ()):
                if downstream not in seen:
                    seen.add(downstream)
                    order.append(downstream)
                    queue.append(downstream)
        return order

    def count(self):
        """Number of prompts registered in the graph."""
        return len(self._feeds)
