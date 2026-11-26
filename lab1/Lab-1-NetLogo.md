# Lab 1 — NetLogo: emergence by hand

Watch three famous models produce what none of their agents was told to do, then build a fourth yourself.

Session 1 · 2 October · about two hours · NetLogo 7 desktop or NetLogo Web · you hand in a .nlogo file and a README

## Where we start

Today's lecture defined an agent — situated, autonomous, reactive, proactive, social — went through the architectures that sit between perception and action, and ended on a claim: put enough simple agents together and the whole does something that no rule mentions. That is emergence. A slide cannot prove it. Two hours of NetLogo can.

The lab has two halves. First you **look**: three classic models from the Models Library, each with one question to answer by moving sliders. Then you **build**: cars on a ring road, four rules per car, and a traffic jam that appears with no accident and no bottleneck. It is the first brick of the course's running example, *a city in motion*; lab 2 rebuilds the same road in Python.

By the end of the lab your folder looks like this:

```
lab1/
├─ city-in-motion.nlogo     the model (NetLogo 7 desktop saves it as .nlogox: fine too)
├─ experiment.csv           the BehaviorSpace table, or your hand-made table
└─ README.md                what you observed, and the answers of section 6
```

Everything below assumes [the setup page](Setup) is done: either NetLogo 7 starts on your machine, or [netlogoweb.org/launch](https://www.netlogoweb.org/launch) opens in your browser. Both work for every section except BehaviorSpace, which only exists on the desktop.

## 1 Emergence in the Models Library · 45 min

Three models, fifteen minutes each at most. In each one, the rules are local — an agent looks at its neighbourhood and acts — and the thing worth looking at is global. Write down what you see as you go; it goes into the README.

On the desktop: **File › Models Library**, then *Sample Models*. In NetLogo Web: the **Search the Models Library** list at the top of the launch page.

![The NetLogo Web launch page with the Models Library list opened on Sample Models/Biology](img/td1-models-library.png)

Figure 1. The Models Library in NetLogo Web. Type part of a name to filter the list; greyed-out models do not run in the browser.

### 1.1 Wolf Sheep Predation

*Sample Models › Biology › Wolf Sheep Predation.* Sheep eat grass, wolves eat sheep, both reproduce with some probability and die when their energy runs out. Nothing in the code says “oscillate”.

![Wolf Sheep Predation running in NetLogo Web: sliders on the left, a population plot with oscillating curves, the world with sheep, wolves and grass](img/td1-wolfsheep.png)

Figure 2. Wolf Sheep Predation with `model-version` set to `sheep-wolves-grass`, after about 500 ticks: the two populations rise and fall out of phase.

1. With the default parameters and `model-version` on `sheep-wolves` (no grass), press **setup**, then **go**. Who survives, and after how many ticks does the story end?

2. Switch to `sheep-wolves-grass`. Find one set of slider values where **both species** are still alive after 1,000 ticks, and one where **both collapse**. Note the values.

3. Run your “both survive” values three times. Does it always work? Keep the answer: section 5 comes back to it.

### 1.2 Flocking

*Sample Models › Biology › Flocking.* Each bird turns a little at each step, looking only at the birds within `vision`. This is Reynolds' boids (1987), the model from the lecture.

![Flocking running in NetLogo Web: a population slider, vision and minimum-separation sliders, three max-turn sliders, and yellow birds grouped in flocks](img/td1-flocking.png)

Figure 3. Flocking after 600 ticks with the default sliders. The flocks were not placed there: every bird started at a random position and heading.

The three sliders that end in `-turn` are the three rules of the lecture. Match each one to its rule, then check by setting it to 0 (the others at their defaults) and pressing **setup** and **go** again:

| Slider | Rule | What you see when it is 0 |
| --- | --- | --- |
| `max-separate-turn` | separation: steer away from a bird that is too close | … |
| `max-align-turn` | alignment: steer towards the average heading of the neighbours | … |
| `max-cohere-turn` | cohesion: steer towards the neighbours' average position | … |

Copy the table into your notes and fill in the last column in one line each. Which of the three, alone, is enough to make birds fly in the same direction?

### 1.3 Segregation

*Sample Models › Social Science › Segregation.* Schelling's model (1971): each household is happy if at least `%-similar-wanted` of its neighbours are like it, and moves to a random empty place otherwise.

![Segregation in NetLogo Web: density 95, %-similar-wanted 30, a grid of orange and blue squares in large clusters, the % similar monitor showing 75.8](img/td1-segregation.png)

Figure 4. `%-similar-wanted` at 30 %, density 95 %, after 18 ticks: every household is satisfied, and the monitor % similar reads 75.8.

This is the threshold experiment of the lecture. Fill in this table, one run per line, and wait for **num-unhappy** to reach 0 (or for 200 ticks) before you read **% similar**:

| `%-similar-wanted` | % similar at the end | ticks needed |
| --- | --- | --- |
| 30 |  |  |
| 50 |  |  |
| 75 |  |  |
| 80 |  |  |

At 30 %, no household minds being in a minority, yet the city ends up far more segregated than anyone asked for. That gap between individual preference and collective outcome is the definition of emergence you will use for the rest of the course. Something different happens above about 75 %: describe it.

## 2 The NetLogo language in 15 minutes · 15 min

Before writing your own model, the few words you need. NetLogo has four kinds of agent:

| Agent | What it is | Built-in variables you will use |
| --- | --- | --- |
| the observer | you: the one who gives orders, from buttons and the Command Center | — |
| turtles | agents that move | `xcor`, `ycor`, `heading`, `color`, `shape`, `size` |
| patches | the cells of the world; they do not move, but they are agents too | `pxcor`, `pycor`, `pcolor` |
| links | connections between two turtles (not used today) | `end1`, `end2` |

And the handful of primitives that do most of the work:

| You write | It means |
| --- | --- |
| `ask turtles [ fd 1 ]` | each turtle, in a random order, runs the block |
| `turtles with [ color = red ]` | the subset that satisfies a condition (an *agentset*) |
| `[ color ] of one-of turtles` | read a variable of another agent; `one-of` picks one at random |
| `neighbors` | the 8 patches around the caller's patch |
| `turtles-on neighbors` | the turtles standing on those patches |
| `globals [ … ]`, `turtles-own [ … ]` | a variable for the whole model, a variable for each turtle |
| `breed [ cars car ]` | a new kind of turtle, with its own name: `cars`, `create-cars`, `cars-own`, `cars-on` |
| `to setup … reset-ticks end` | the convention: **setup** builds the world and starts the clock |
| `to go … tick end` | **go** is one step; a *forever* button repeats it, `tick` advances the clock |

### 2.1 A rumour, in 25 lines

Start a blank model (**File › New**, desktop or Web), open the **Code** tab (in NetLogo Web, the **NetLogo Code** panel under the model) and paste:

*Code tab — a blank model*

```netlogo
globals [ informed-share ]   ; one value, seen by everybody
turtles-own [ informed? ]    ; one value per turtle

to setup
  clear-all
  create-turtles 200 [
    setxy random-xcor random-ycor
    set informed? false
    set color gray
  ]
  ask one-of turtles [ set informed? true  set color red ]
  reset-ticks
end

to go
  ask turtles [ rt random 60 - 30  fd 1 ]
  ask turtles with [ informed? ] [
    ask turtles-on neighbors [ set informed? true  set color red ]
  ]
  set informed-share count turtles with [ informed? ] / count turtles
  if informed-share = 1 [ stop ]
  tick
end
```

Add two buttons on the Interface: `setup`, and `go` with **Forever** ticked. On the desktop, right-click an empty spot of the Interface tab › **Button**; in NetLogo Web, first click the padlock (**Mode: Interactive** becomes **Authoring**), then right-click. Press **setup**, then **go**: one red turtle, then a red stain that spreads until everybody knows.

Now talk to the model directly, from the **Command Center** (desktop: bottom of the Interface tab; Web: the panel of that name), with the model stopped:

*Command Center*

```netlogo
observer> show count turtles with [ informed? ]
observer: 200
observer> show [ color ] of one-of turtles
observer: 15
observer> ask patches with [ pxcor = 0 ] [ set pcolor blue ]
observer> ask one-of patches [ ask neighbors [ set pcolor yellow ] ]
```

Colours are numbers: `15` is `red`, `gray - 3` is a darker grey. Patches keep their colour until told otherwise, which is why the blue line stays. Do not save this model; it was the warm-up.

## 3 Build “a city in motion” · 40 min

The Models Library has a traffic model, *Sample Models › Social Science › Traffic Basic*. Open it for a minute: one lane, cars that accelerate and decelerate by small fractions, and a jam that moves backwards.

![Traffic Basic in NetLogo Web: twenty blue cars and one red car on a grey road, and a plot of red car speed, min speed and max speed](img/td1-traffic-basic.png)

Figure 5. Traffic Basic after 700 ticks. The minimum speed (blue) sits at 0: somewhere on the road, a car is always stopped.

![The NetLogo Code panel of Traffic Basic showing the go, slow-down-car and speed-up-car procedures](img/td1-code-traffic.png)

Figure 6. Its `go`: each car looks at `patch-ahead 1`, then slows down or speeds up. Twenty lines, and no line mentions a jam.

You will now write your own version, with the rules from the lecture: Nagel and Schreckenberg's cellular automaton (1992). The road is a ring of 100 cells, a car occupies one cell, and its speed is a whole number of cells per tick. At every tick, every car applies, in this order:

1. **Accelerate.** If `speed < max-speed`, add 1.

2. **Do not crash.** If there are fewer free cells ahead than `speed`, slow down to that number.

3. **Dawdle.** With probability `p-brake`, take 1 off (if the speed is not already 0).

4. **Move** `speed` cells forward.

All cars decide first, from the same picture of the road, and only then do they all move. That is a *synchronous* update, and it is why `go` below has two `ask`s and not one.

### 3.1 A new model and its world

**File › New**. Then set the world to a single row of 100 cells that wraps around, so that a car leaving on the right comes back on the left: desktop, the **Settings…** button of the Interface toolbar; Web, authoring mode, right-click the black view › **Edit**.

| Setting | Value |
| --- | --- |
| `min-pxcor` / `max-pxcor` | `0` / `99` |
| `min-pycor` / `max-pycor` | `-2` / `2` |
| Patch size | `9` |
| World wraps horizontally / vertically | yes / no |

### 3.2 The Interface widgets

Add these before writing the code: a slider *is* a global variable, and the code will not compile until the variables it uses exist. The name you type in the slider's **Global variable** field is the name the code uses, character for character.

| Widget | Name / command | Settings |
| --- | --- | --- |
| Button | `setup` | Forever unticked |
| Slider | `number-of-cars` | min 1, increment 1, max 90, value 25 |
| Slider | `max-speed` | min 1, increment 1, max 10, value 5 |
| Slider | `p-brake` | min 0, increment 0.01, max 0.5, value 0.2 |

### 3.3 Increment 1: a road and its cars

*Code tab — the whole tab, for now*

```netlogo
breed [ cars car ]
cars-own [ speed ]       ; in cells per tick: 0, 1, ..., max-speed

to setup
  clear-all
  ask patches with [ pycor = 0 ] [ set pcolor gray - 3 ]   ; the road: one lane
  set-default-shape cars "car"
  ask n-of number-of-cars patches with [ pycor = 0 ] [
    sprout-cars 1 [
      set heading 90     ; east, along the road
      set speed 0
      set color white
    ]
  ]
  reset-ticks
end
```

Press **Check** (desktop) or **Recompile Code** (Web), then **setup**: 25 white cars on a grey row, at random places, never two on the same cell, because each car is sprouted by a different road patch. Press **setup** again with other values of `number-of-cars`.

### 3.4 Increment 2: the four rules

Add, below `setup`:

*Code tab — after setup*

```netlogo
to go
  ask cars [ adjust-speed ]   ; every car decides, from the same picture of the road...
  ask cars [ fd speed ]       ; ...then every car moves
  tick
end

to adjust-speed  ; car procedure: the Nagel-Schreckenberg rules
  ;; 1. accelerate, up to the speed limit
  if speed < max-speed [ set speed speed + 1 ]
  ;; 2. never drive into what is ahead
  let free free-cells-ahead
  if speed > free [ set speed free ]
  ;; 3. sometimes brake for no reason
  if speed > 0 and random-float 1 < p-brake [ set speed speed - 1 ]
end

to-report free-cells-ahead  ; car reporter: empty cells before the next car
  let d 1
  while [ d <= max-speed and not any? cars-on patch-ahead d ] [ set d d + 1 ]
  report d - 1
end
```

Rule 4 is the `fd speed` in `go`. A `to-report` procedure returns a value; `free-cells-ahead` never looks further than `max-speed` cells, because nothing beyond can matter this tick. Add the button `go`, **Forever** ticked, then **setup** and **go**. Slow the model down with the speed slider at the top if the cars are a blur.

### 3.5 Increment 3: make the jam visible

All the cars are white, so you cannot tell a jam from a queue at a red light that is not there. Colour each car by its speed. In `go`, change the second `ask` so that it reads:

*Code tab — in go, replaces `ask cars [ fd speed ]`*

```netlogo
  ask cars [ fd speed  recolor ]   ; ...then every car moves
```

and add the procedure at the end of the tab:

*Code tab — at the end*

```netlogo
to recolor  ; car procedure: red when stopped, yellow when slowed down, white at full speed
  ifelse speed = 0
    [ set color red ]
    [ ifelse speed < max-speed [ set color yellow ] [ set color white ] ]
end
```

Then three widgets to measure what you see:

| Widget | Name | Settings |
| --- | --- | --- |
| Plot | `mean speed` | X axis label `ticks`, Y axis label `cells per tick`, Y min 0, Y max 5, auto scale on; one pen, update command `plot mean [ speed ] of cars` |
| Monitor | `mean speed` | reporter `mean [ speed ] of cars`, 2 decimal places |
| Monitor | `stopped cars` | reporter `count cars with [ speed = 0 ]`, 0 decimal places |

Press **setup**, then **go**, and watch a red cluster. It is a **phantom jam**: nobody crashed, the road is the same everywhere, and still cars stop. Follow one cluster with your eyes: it moves *backwards*, against the traffic, while each car in it moves forwards. Then try:

- `number-of-cars` at 10, then 40, with `p-brake` at 0.2;

- the same two values with `p-brake` at 0. Press **setup** after each change.

![The finished city-in-motion model in NetLogo Web: sliders, a traffic-light switch, the mean speed plot, two monitors, and the ring road with white, yellow and red cars](img/td1-city-running.png)

Figure 7. The finished model in NetLogo Web, with the traffic light of section 4 switched on: red cars are stopped, yellow ones are slowed down, white ones drive at `max-speed`.

## 4 A new agent type: the traffic light · 20 min

Your city has one kind of agent. Add a second one, with its own behaviour: a traffic light that switches colour every `light-period` ticks. Cars do not know about the light's timer; they only see a red light as an obstacle, exactly as they see a car.

Two widgets first:

| Widget | Name | Settings |
| --- | --- | --- |
| Switch | `traffic-light?` | off |
| Slider | `light-period` | min 5, increment 5, max 100, value 30, units `ticks` |

Then five changes to the code. A new breed, **above** the line `breed [ cars car ]` — breeds declared later are drawn on top, and you want the cars over the light:

*Code tab — first line*

```netlogo
breed [ lights light ]   ; declared first, so cars are drawn on top of it
```

In `setup`, just before `reset-ticks`:

*Code tab — in setup, before reset-ticks*

```netlogo
  if traffic-light? [
    ask patch 50 0 [
      sprout-lights 1 [ set shape "circle"  set color green ]
    ]
  ]
```

In `go`, as the first line, so that the light acts before the cars decide:

*Code tab — first line of go*

```netlogo
  ask lights [ if ticks mod light-period = 0 [ toggle ] ]
```

Replace `free-cells-ahead`, so that a red light counts as an obstacle, and add the reporter it now uses:

*Code tab — replaces free-cells-ahead*

```netlogo
to-report free-cells-ahead  ; car reporter: empty cells before the next car or red light
  let d 1
  while [ d <= max-speed and not blocked? (patch-ahead d) ] [ set d d + 1 ]
  report d - 1
end

to-report blocked? [ p ]  ; car reporter: is there a car, or a red light, on patch p?
  report any? cars-on p or any? (lights-on p) with [ color = red ]
end
```

And the light's only behaviour, at the end of the tab:

*Code tab — at the end*

```netlogo
to toggle  ; light procedure: red becomes green, green becomes red
  ifelse color = red [ set color green ] [ set color red ]
end
```

Your code tab should now match the reference model, [city-in-motion.nlogo](files/td1/city-in-motion.nlogo) — open it only to find a difference, not instead of typing. Turn `traffic-light?` on, press **setup** and **go**. A queue forms behind the light at each red phase and dissolves at each green one.

**Measure its effect.** With 25 cars and `p-brake` 0.2, run 500 ticks without the light, then 500 ticks with it, and note the **mean speed** monitor each time. Do the same with 10 cars and with 50 cars. When does the light cost almost nothing, and why?

## 5 Experiments · 20 min

One run is an anecdote: `random-float` in rule 3 and `n-of` in `setup` make every run different. To say something about the model you need many runs, over a grid of parameter values, and a table.

### 5.1 On the desktop: BehaviorSpace

**Tools › BehaviorSpace › New**, and fill in the experiment:

*BehaviorSpace — Vary variables as follows*

```
["number-of-cars" [5 5 50]]
["p-brake" 0 0.1 0.2 0.3]
["max-speed" 5]
["traffic-light?" false]
```

| Field | Value |
| --- | --- |
| Repetitions | `5` |
| Measure runs using these reporters | `mean [ speed ] of cars` |
| Run metrics every step | unticked: one measurement, at the end of each run |
| Setup commands / Go commands | `setup` / `go` |
| Time limit | `500` |

`[5 5 50]` means from 5 to 50 in steps of 5: ten values, times four values of `p-brake`, times five repetitions, 200 runs. Press **Run**, choose **Table output**, untick **Update view** and **Update plots and monitors** so it runs fast, and save the file as `experiment.csv`. Open it in a spreadsheet (the first six lines are a header) and plot mean speed against `number-of-cars`, one curve per `p-brake`. Then plot the **flow**, `number-of-cars / 100 × mean speed`: this is the fundamental diagram of the lecture. At what density is the flow highest?

### 5.2 In NetLogo Web: by hand

NetLogo Web has no BehaviorSpace. Use the Command Center to run 500 ticks and print the result, without pressing anything:

*Command Center*

```netlogo
observer> setup repeat 500 [ go ] show mean [ speed ] of cars
observer: 2.36
```

Your number will differ. Fill a smaller grid by hand — `number-of-cars` 10, 25, 50 × `p-brake` 0, 0.2 × 3 repetitions — in a spreadsheet saved as `experiment.csv`, one row per run.

### 5.3 How many repetitions?

Take one cell of your grid, say 25 cars and `p-brake` 0.2. Compute the mean of your repetitions and their standard deviation *s*. The uncertainty on the mean is about *s* / √*n* for *n* repetitions. How many repetitions would you need for that uncertainty to fall below 0.05 cell per tick? Is it the same number for 10 cars and for 50?

## 6 Questions to answer in the README · 10 min

*lab1/README.md*

```
# Lab 1 — A city in motion (NetLogo)

Names:

## What I observed in the Models Library

- Wolf Sheep Predation: values where both survive / both collapse.
- Flocking: the table of the three -turn sliders.
- Segregation: the % similar table, and what happens above 75 %.

## Questions

1. What is emergent in your traffic model? Name one property of the whole
   road that no rule of a single car mentions.
2. Which of the four rules causes the phantom jams? Give the experiment that
   shows it.
3. What changes with p-brake = 0? Answer for 10 cars and for 40 cars.
4. What does the traffic light cost in mean speed, at 10, 25 and 50 cars?
   When does it cost almost nothing, and why?
5. Why do you need repetitions, and how many did you need (section 5.3)?
```

> Write what you saw, not what you expected. If a curve does not look like the one in the lecture, say so and give the parameter values; an honest odd result is worth more than a copied textbook sentence.

## Before you leave the room

Show me, on your screen:

- your model running, cars coloured by speed, with the traffic light switched on;

- the **mean speed** plot after a few hundred ticks;

- `experiment.csv`, from BehaviorSpace or by hand;

- the five answers in `README.md` — a few lines each.

Then put `city-in-motion.nlogo` (or `.nlogox`), `experiment.csv` and `README.md` in one folder and hand it in. What you show at the end of the lab is the preparation for the practical exam of 24–25 November. What is assessed is that you can say which rule produces which behaviour, not how fast you typed.

## What lab 2 adds

**The same road, in Python.** Lab 2 rebuilds Schelling's city and then this ring road with Mesa 3: the same four rules, written as a `step` method of a Python class. You will see what NetLogo did for you without asking — the scheduler, the grid, the plot — and what you gain by doing it yourself: a model you can test, version and run 10,000 times from a script.

**Experiments become code.** BehaviorSpace becomes `mesa.batch_run`, and the spreadsheet becomes a pandas DataFrame. Keep your `experiment.csv`: the Mesa model must reproduce it, and the comparison is the first question of lab 2.

## If something refuses

| What you see | What to do |
| --- | --- |
| NetLogo 7 does not start, or complains about Java | NetLogo 7 ships with its own Java; reinstall it from the official installer rather than a zip. On a locked lab machine, use [NetLogo Web](https://www.netlogoweb.org/launch): everything except BehaviorSpace works there. |
| NetLogo Web: how do I save? | Your model lives in the browser tab and is lost when you close it. Click **NetLogo** next to **Export:** at the top right of the model to download a `.nlogo` file; reload it later with **Upload a Model**. Do it after each increment. |
| `Nothing named NUMBER-OF-CARS has been defined.` | The slider is missing, or its **Global variable** field is spelled differently. Same for `MAX-SPEED`, `P-BRAKE`, `TRAFFIC-LIGHT?`, `LIGHT-PERIOD`. |
| `Nothing named RECOLOR has been defined.` (or `TOGGLE`, `BLOCKED?`) | You changed the call before adding the procedure. Add the procedure from section 3.5 or 4. |
| `Nothing named CARS has been defined.` or `SPROUT-CARS` not recognised | The line `breed [ cars car ]` is missing or misspelled; it must be at the top of the Code tab, before any procedure. |
| `Expected a closing bracket`, `Expected command` | A `[` or `]` is missing, often in `setup` after pasting section 4. The error highlights where NetLogo noticed it, which is usually just after the real mistake. |
| The cars do not move at all | Either `go` is a once button (tick **Forever**), or the road is full: with 90 cars on 100 cells almost every car is red, which is the right answer. |
| The cars stop at the right edge of the view | The world does not wrap horizontally. Re-open the world settings of section 3.1. |
| The light never appears | Switch `traffic-light?` on **before** pressing **setup**: the light is created in `setup`. |
