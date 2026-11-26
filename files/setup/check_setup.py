"""Check that the machine is ready for the Multi-Agent Systems labs.

Run it from your course folder, with the virtual environment active:

    python check_setup.py

It prints the versions of the tools, then runs a tiny Mesa 3 model for ten
steps: 50 agents who each start with one coin and, at every step, give one
coin to another agent picked at random (a minimal Boltzmann wealth model).
Nobody is greedy, yet inequality appears: watch the Gini index climb.
"""

import platform
import sys

import matplotlib
import mesa
import numpy as np
import solara


class Trader(mesa.Agent):
    """An agent that owns some coins and gives one away at each step."""

    def __init__(self, model):
        super().__init__(model)
        self.wealth = 1

    def step(self):
        if self.wealth == 0:
            return
        other = self.random.choice(list(self.model.agents))
        other.wealth += 1
        self.wealth -= 1


class Market(mesa.Model):
    """N traders, no space, random exchanges."""

    def __init__(self, n=50, rng=42):
        super().__init__(rng=rng)
        Trader.create_agents(self, n)

    def gini(self):
        w = np.sort(np.array([a.wealth for a in self.agents]))
        n = len(w)
        return (2 * np.arange(1, n + 1) - n - 1) @ w / (n * w.sum())

    def step(self):
        self.agents.shuffle_do("step")


def main():
    print(f"Python      {platform.python_version()}  ({sys.executable})")
    print(f"Mesa        {mesa.__version__}")
    print(f"numpy       {np.__version__}")
    print(f"matplotlib  {matplotlib.__version__}")
    print(f"solara      {solara.__version__}")
    print()

    model = Market(n=50, rng=42)
    print(f"step  0   agents {len(model.agents)}   richest {max(a.wealth for a in model.agents)}   gini {model.gini():.3f}")
    for _ in range(10):
        model.step()
        richest = max(a.wealth for a in model.agents)
        broke = sum(1 for a in model.agents if a.wealth == 0)
        print(f"step {model.steps:2d}   broke {broke:2d}   richest {richest}   gini {model.gini():.3f}")

    total = sum(a.wealth for a in model.agents)
    assert total == 50, "coins were created or destroyed"
    print()
    print("All good: your machine is ready for the labs.")


if __name__ == "__main__":
    main()
