# Setting up your machine

NetLogo before lab 1; Python and Mesa before lab 2.

About 20 to 30 minutes, most of it downloads · Windows, macOS or Linux

Two tools carry the labs. **NetLogo** is a complete environment for agent-based models — editor, simulator and plots in one window — and it is what lab 1 uses. **Mesa** is a Python library that does the same job in code you write yourself; labs 2 to 4 and the project use it. The practical exam on 24 and 25 November uses both, on the university machines.

Each section ends with something you can check. If you see what is shown here, that tool is done and you can move on. Commands are given for Windows PowerShell first, then for macOS and Linux.

## 1 NetLogo 7

NetLogo is free and comes with its own Java: there is nothing else to install. The current version is **7.0.4**.

1. Open the official download page, [netlogo.org/download](https://www.netlogo.org/download/), and choose your system. The download buttons are under a short form (name, e-mail) that NetLogo uses to count its users.

2. **Windows**: take *Download (64-bit)*, which gives `NetLogo-7.0.4-64.msi`. Run it and accept every default.

3. **macOS**: take *Download (Silicon)* for an M1 to M4 Mac, *Download (Intel)* otherwise. Open the `.dmg` and drag the `NetLogo 7.0.4` folder into *Applications*.

4. **Linux**: take *Download (64-bit)*, which gives `NetLogo-7.0.4-64.tgz`, and unpack it wherever you keep programs.

*terminal — Linux only*

```
$ tar xzf NetLogo-7.0.4-64.tgz -C ~/
$ "$HOME/NetLogo 7.0.4/bin/NetLogo"
```

### First launch

1. Start **NetLogo 7.0.4** from the Start menu (Windows), from *Applications › NetLogo 7.0.4* (macOS), or with the command above (Linux). Do not start *NetLogo 3D* or *HubNet*, which are installed next to it.

2. An empty model opens, with three tabs at the top: **Interface**, **Info** and **Code**.

3. Open **File › Models Library**, then *Sample Models › Biology › Wolf Sheep Predation*, and click *Open*.

4. Click **setup**, then **go**. Sheep and wolves start to move, and the plot of the two populations begins to oscillate. Click **go** again to stop.

If you got this far, NetLogo is done. Lab 1 starts from this same library.

### No installation possible? NetLogo Web

On a machine where you cannot install anything — a Chromebook, a borrowed laptop — open [netlogoweb.org/launch](https://www.netlogoweb.org/launch). It runs most of the Models Library in the browser: type the name of a model in *Search the Models Library*.

![NetLogo Web, with the Models Library list open over the Wolf Sheep Predation model](img/setup-models-library.png)

Figure 1. NetLogo Web, with the Models Library list open. The desktop version shows the same library as a tree, under *File › Models Library*.

> NetLogo Web is a fallback, not a replacement. It has no BehaviorSpace, the tool that runs a model many times with different parameters; some models are greyed out because they do not run there yet; and nothing is saved when you close the tab — use the export buttons at the top right of the model to download your work. The practical exam uses the desktop version.

## 2 Python 3.12

Labs 2 to 4 run on Python. You do not need Anaconda, and you do not need an IDE licence.

### Windows

1. Open [python.org/downloads/release/python-31210](https://www.python.org/downloads/release/python-31210/) — Python 3.12.10, the last 3.12 release with a Windows installer — and take *Windows installer (64-bit)*.

2. Run it. On the first screen, tick **Add python.exe to PATH** before clicking *Install Now*.

3. Close the installer and open a **new** PowerShell window: the change to PATH only reaches windows opened afterwards.

![The Python installer, first screen, with Add python.exe to PATH ticked](img/setup-python-installer-path.png)

Figure 2. The first screen of the installer, with *Add python.exe to PATH* ticked. This one was taken with a 3.13 installer; the 3.12.10 screen is the same apart from the number.

> If you miss that checkbox, the terminal will answer *“python is not recognized”* in every later step. Run the installer again, choose *Modify*, and add it.

### macOS and Linux

*terminal — macOS, with Homebrew*

```
$ brew install python@3.12
```

*terminal — Ubuntu or Debian*

```
$ sudo apt update && sudo apt install -y python3.12 python3.12-venv
```

### Check

*terminal*

```
PS> python --version
Python 3.12.10
```

On macOS and Linux the command is `python3 --version`. Any 3.12 version is fine; the labs are tested with 3.12.

## 3 VS Code

1. Install it from [code.visualstudio.com](https://code.visualstudio.com/).

2. Open the Extensions view — the icon in the left bar, or <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>X</kbd>.

3. Search for **Python**, published by Microsoft, and install it.

![VS Code Extensions view with the Microsoft Python extension](img/setup-vscode-python-extension.png)

Figure 3. The Extensions view, with the Microsoft Python extension selected.

VS Code has a terminal built in: <kbd>Ctrl</kbd>+<kbd>`</kbd> opens it at the bottom, already in the folder you have open. Every command in these labs can be typed there.

## 4 Git

Your project lives in a Git repository, and that repository is what you hand in before the defence in January. Start using it from lab 2.

- Windows: [git-scm.com/download/win](https://git-scm.com/download/win), accepting every default.

- macOS: `brew install git`

- Ubuntu or Debian: `sudo apt install -y git`

Then tell Git who you are — this is what will appear in your commits:

*terminal*

```
PS> git --version
git version 2.55.0.windows.5
PS> git config --global user.name "Your Name"
PS> git config --global user.email "your.name@edu.univ-eiffel.fr"
```

## 5 The course folder

One folder, `mas`, holds the whole course. Inside it, a virtual environment keeps the packages of this course separate from your system Python.

*terminal — Windows PowerShell*

```
PS> cd $HOME\Documents
PS> mkdir mas
PS> cd mas
PS> python -m venv .venv
PS> .\.venv\Scripts\Activate.ps1
(.venv) PS C:\Users\you\Documents\mas>
```

*terminal — macOS or Linux*

```
$ cd ~/Documents && mkdir mas && cd mas
$ python3.12 -m venv .venv
$ source .venv/bin/activate
(.venv) you@machine mas %
```

The prompt now begins with `(.venv)`. It must begin with it every time you work on the course; if it does not, activate the environment again from the `mas` folder.

> If PowerShell refuses to activate with *“running scripts is disabled on this system”*, allow it for this window only and try again:

*terminal*

```
PS> Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
PS> .\.venv\Scripts\Activate.ps1
```

Then install Mesa, with the extras it recommends: the browser interface (Solara), plots (Matplotlib, Altair) and networks (NetworkX). The quotes matter, because of the brackets and the `<`.

*terminal — in mas/, with (.venv) active*

```
PS> pip install "mesa[rec]>=3.5,<4"
...
Successfully installed MarkupSafe-3.0.3 altair-6.3.0 ... matplotlib-3.11.2 ...
  mesa-3.5.1 ... networkx-3.7 numpy-2.5.3 ... pandas-3.0.6 ... scipy-1.18.1 ...
  solara-1.63.1 ...
```

It takes a minute or two and installs some eighty-five packages. A final `[notice]` that a new release of pip is available can be ignored.

## 6 The check script

Download [`check_setup.py`](files/setup/check_setup.py) into your `mas` folder. It prints the versions of what you installed, then runs a tiny Mesa model for ten steps: fifty agents who each start with one coin and, at every step, give a coin to another agent picked at random. Nobody is greedy; watch the Gini index all the same.

*mas/check_setup.py — the model part*

```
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

    def step(self):
        self.agents.shuffle_do("step")
```

*terminal — in mas/, with (.venv) active*

```
PS> python check_setup.py
Python      3.12.0  (C:\Users\you\Documents\mas\.venv\Scripts\python.exe)
Mesa        3.5.1
numpy       2.5.3
matplotlib  3.11.2
solara      1.63.1

step  0   agents 50   richest 1   gini 0.000
step  1   broke 21   richest 4   gini 0.570
step  2   broke 21   richest 5   gini 0.574
step  3   broke 24   richest 5   gini 0.633
step  4   broke 24   richest 5   gini 0.641
step  5   broke 24   richest 5   gini 0.646
step  6   broke 24   richest 4   gini 0.642
step  7   broke 22   richest 5   gini 0.617
step  8   broke 26   richest 4   gini 0.659
step  9   broke 25   richest 4   gini 0.630
step 10   broke 21   richest 5   gini 0.574
All good: your machine is ready for the labs.
```

Your first line shows your own Python version and folder. Two things to look at. The path in it must end in `mas\.venv\...` (or `mas/.venv/...`): it proves the script ran in the course environment, not in your system Python. And the ten steps should be exactly these, on any machine: the model is seeded (`rng=42`), so the same seed gives the same run. Change the seed and run again to see a different one.

Your folder holds two things so far:

```
mas/
├─ .venv/           the virtual environment. Never edited, never committed.
└─ check_setup.py
```

## 7 Optional: a Mesa model in the browser

Mesa ships with examples, and with an interface that shows a model in the browser, built on Solara. To open the Schelling segregation example — the model you rewrite yourself in lab 2:

*terminal — Windows, in mas/, with (.venv) active*

```
PS> solara run .venv\Lib\site-packages\mesa\examples\basic\schelling\app.py
Solara server is starting at http://localhost:8765
```

*terminal — macOS or Linux, in mas/, with (.venv) active*

```
$ solara run .venv/lib/python3.12/site-packages/mesa/examples/basic/schelling/app.py
```

Your browser opens on `http://localhost:8765`, with the controls on the left: **Step**, the ▶ button to run, **Reset**, and sliders for the model parameters. Stop the server with <kbd>Ctrl</kbd>+<kbd>C</kbd> in the terminal.

> If the controls appear but the grid and the plot stay blank, the model is still running — the *Time* counter goes up when you click **Step** — and only the drawing fails. Nothing in the labs depends on this interface; tell me at the start of lab 2.

## 8 If something refuses

| What you see | Why | What to do |
| --- | --- | --- |
| macOS: *“NetLogo cannot be opened because the developer cannot be verified”* | Gatekeeper blocks applications downloaded outside the App Store | In *Applications*, right-click NetLogo, choose *Open*, then *Open* again; or use *System Settings › Privacy & Security › Open Anyway* |
| NetLogo will not install: no administrator rights | The university or company machine is locked | Use [NetLogo Web](https://www.netlogoweb.org/launch) for lab 1, and install the desktop version on your own machine before the exam |
| `python : The term 'python' is not recognized` | Python is not on the PATH, or the window predates the installation | Open a new terminal. If it persists, run the installer again, choose *Modify*, and tick *Add python.exe to PATH* |
| `running scripts is disabled on this system` | PowerShell blocks the activation script | `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`, then activate again |
| `pip : command not found`, or `ModuleNotFoundError: No module named 'mesa'` | The virtual environment is not active | Return to `mas` and activate it; the prompt must show `(.venv)` |
| `ERROR: No matching distribution found for mesa` | The environment was made with a Python older than 3.12 | Delete `.venv`, then create it again with `py -3.12 -m venv .venv` (Windows) or `python3.12 -m venv .venv` |
| `solara : The term 'solara' is not recognized` | Mesa was installed without the `[rec]` extras, or outside the environment | Activate the environment and run the `pip install` line of section 5 again, quotes included |
