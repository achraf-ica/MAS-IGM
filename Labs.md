# Lab material

A city in motion, built four times over.

NetLogo 7 · Python 3.12 · Mesa 3 · four labs of about two hours, after each lecture

The labs follow one city: cars on a road, travellers who need a ride, taxis that want one. In lab 1 you watch it happen in NetLogo and change its rules by hand, until a traffic jam appears that nobody caused. In lab 2 you write the same road again, from an empty file, in Python with Mesa. In lab 3 the agents start to talk: taxis bid for travellers, by the Contract Net Protocol and then by auction. In lab 4 the city is yours: the project, which you defend in January.

![The four labs: NetLogo, Mesa, agents that talk, and the project](img/labs-overview.svg)

*Figure 1. The four labs. Each one keeps what the previous one built and adds one idea; the practical exam draws on all of them.*

## The four labs

| Lab | Date | What you add | What you can do at the end |
| --- | --- | --- | --- |
| [1](Lab-1-NetLogo) | 2 Oct | NetLogo models from the Models Library — Wolf Sheep Predation, Flocking, Segregation, Traffic Basic — then a change to their rules, then a road written by hand | Run a model, read its code, change one rule, and say what changed at the level of the whole |
| 2 | 16 Oct | The same ideas in Python with Mesa 3: Schelling's segregation from scratch, then traffic on a ring road, data collection and a parameter sweep | Write an agent-based model from an empty file, run it many times, and plot what it does |
| 3 | 27 Oct | Messages between agents: taxis and travellers, dispatch by the Contract Net Protocol, then auctions, and an Axelrod tournament | Compare a central dispatcher with agents that negotiate, with numbers rather than opinions |
| 4 | 10 Nov | The project: a multi-agent system for urban mobility, its ODD description, the first experiments | Explain what your agents are, what they decide, and what your experiments show |

## How a lab is organised

Each lab page opens with a short section called *Where we left off*: what runs at the end of the previous lab, the one thing it cannot do, and what today adds. Then come numbered steps. Each step gives the exact command, the exact file or the exact NetLogo code, with what you should see; when what you see differs, that is a problem to solve before going on.

The last section of every lab is *Before you leave the room*: what you show me, and the two or three questions you answer in your `README.md`. Labs 1 to 3 may be done alone or next to someone; the project started in lab 4 is done in groups.

> The labs are the preparation for the practical exam. On 24 and 25 November, 16:15–18:15, the exam takes place in person, on the machines, with NetLogo and Mesa: you will be asked to do alone, against the clock, the kind of thing the labs make you do with help. A lab you skipped is a tool you will meet for the first time in the exam room.

## Conventions

Commands are shown with the prompt of the system they run on. Type what follows the prompt, not the prompt itself. Lines without a prompt show example output.

*terminal*

```
PS> python --version
Python 3.12.10
```

`PS>` is Windows PowerShell and `$` is macOS or Linux. Where the two differ, both are given.

Files are shown with their path above them. The path is relative to your course folder, so `mas/check_setup.py` means the file `check_setup.py` inside your `mas` folder.

*mas/check_setup.py*

```
class Trader(mesa.Agent):
    def __init__(self, model):
        super().__init__(model)
        self.wealth = 1
```

NetLogo code is shown the same way, with the tab of the model it goes in as its label.

*NetLogo — Code tab*

```netlogo
to go
  ask turtles [ fd 1 ]
  tick
end
```

## Before lab 1

Install the tools: [Setting up your machine](Setup). It takes twenty to thirty minutes, most of it downloads, and the first step of lab 1 assumes that at least NetLogo is there. If you cannot install anything on the machine you have, NetLogo Web runs lab 1 in a browser.
