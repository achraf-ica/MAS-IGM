# Lab 2 — Agents that talk: communication in the city

Give the cars of lab 1 a way to tell each other what they know, seven times over, and measure what each way costs and what it buys.

After the session 3 lecture · about two hours · NetLogo 7 desktop or NetLogo Web · you hand in a .nlogo file, a results table and a README

## Where we left off

At the end of lab 1, every car of `city-in-motion.nlogo` knows only what it **perceives**: the five cells in front of it (`max-speed`). That is enough not to crash — rule 2 sees to it — but not enough to drive well. A queue twenty cells ahead is invisible; the car arrives at full speed and has to drop from 5 to 0 in one tick. The traffic light “tells” cars to stop without sending a single message: they just see it.

Today the cars talk. You keep **your lab 1 model** — same road, same four rules, same light — and add one thing: what a car *hears* may lower its speed, gently, before it sees the problem. You will implement every mechanism of the lecture in that model, one value of a chooser `talk` at a time:

| `talk` | Kind | Section |
| --- | --- | --- |
| `none` | perception only: lab 1 | 1 |
| `brake lights` | a signal: show your state, whoever looks reads it | 2.1 |
| `marks` | stigmergy: write on the road, the mark fades | 2.2 |
| `blackboard` | a shared memory everybody reads and writes | 2.3 |
| `unicast` | a message to one agent: the car behind | 3.2 |
| `broadcast` | a message to every car within range | 3.3 |
| `subscribe` | publish / subscribe: the light informs whoever asked | 4 |
| `request` | a protocol, FIPA-Request: an ambulance asks the light for green | 5 |

For each one you will measure two numbers: **hard brakes per tick** (a car whose speed drops by 3 or more in one tick: the price of late information) and **messages per tick** (the price of talking).

By the end of the lab your folder looks like this:

```
lab2/
├─ city-talks.nlogo     your lab 1 model, extended (or .nlogox)
├─ results.csv          one row per value of talk, from section 6
└─ README.md            the answers of section 8
```

If your lab 1 model does not run, start from the reference [city-in-motion.nlogo](files/td1/city-in-motion.nlogo). The finished model of today is [city-talks.nlogo](files/session3/city-talks.nlogo): open it only to find a difference, not instead of typing.

## 1 Listen, decide, move, tell · 20 min

Open your lab 1 model and save it at once as `lab2/city-talks.nlogo` (**File › Save As**; in NetLogo Web, **Export: NetLogo** downloads it).

### 1.1 The world and the widgets

The new mechanisms draw next to the road — who listened, on the row below it; the radio range and the blackboard, on the rows above. The world needs one more row on each side:

| Setting | Value |
| --- | --- |
| `min-pycor` / `max-pycor` | `-3` / `3` (was `-2` / `2`) |

Then four widgets. The chooser gets all eight values now, even if most of them do nothing yet:

| Widget | Name | Settings |
| --- | --- | --- |
| Chooser | `talk` | choices, one per line or separated by spaces: `"none" "brake lights" "marks" "blackboard" "unicast" "broadcast" "subscribe" "request"` |
| Slider | `talk-range` | min 1, increment 1, max 30, value 15, units `cells` |
| Monitor | `messages / tick` | reporter `sent`, 0 decimal places |
| Monitor | `hard brakes / tick` | reporter `hard-brakes`, 0 decimal places |

The monitors will show an error until the code below defines `sent` and `hard-brakes`; that is expected.

### 1.2 Every tick: listen, decide, move, tell

Replace the line `cars-own [ speed ]` by:

*Code tab — replaces cars-own*

```netlogo
globals [ sent  hard-brakes ]           ; messages sent and hard brakes this tick
cars-own [ speed  last-speed  advice ]  ; ADVICE: the speed that what I heard allows me
```

Replace `go` by this version. Two new lines matter: cars now **tell** after everyone has moved, and what is told at tick *t* is heard at tick *t* + 1 — one tick of delay, for every mechanism. The other new lines only count and draw.

*Code tab — replaces go*

```netlogo
to go
  set sent 0
  set hard-brakes 0
  ask patches with [ abs pycor = 1 ] [ set pcolor black ]   ; drawing only: clear the rows next to the road
  ask lights [ if ticks mod light-period = 0 [ toggle ] ]
  ask cars [ adjust-speed ]          ; every car listens and decides, from the same picture of the road...
  ask cars [ fd speed  recolor ]     ; ...then every car moves...
  ask cars with [ advice < max-speed ] [ ask patch-at 0 -1 [ set pcolor turquoise - 2 ] ]   ; drawing only: who listened
  ask cars [ tell ]                  ; ...then talks: the others hear it at the next tick
  tick
end
```

Replace `adjust-speed`. Rule 1 changes: instead of accelerating up to `max-speed`, a car accelerates up to its `advice`, and if it is already faster it slows down by one — gently. `advice` starts at `max-speed` and only `listen` can lower it. Rules 2 and 3 are unchanged: safety still comes from perception, never from a message.

*Code tab — replaces adjust-speed*

```netlogo
to adjust-speed  ; car procedure
  set last-speed speed
  set advice max-speed
  listen                                             ; what the others said may lower ADVICE
  ;; 1. accelerate up to the advice -- or slow down gently towards it
  ifelse speed < advice [ set speed speed + 1 ] [ if speed > advice [ set speed speed - 1 ] ]
  ;; 2. never drive into what is ahead
  let free free-cells-ahead
  if speed > free [ set speed free ]
  ;; 3. sometimes brake for no reason
  if speed > 0 and random-float 1 < p-brake [ set speed speed - 1 ]
  if last-speed - speed >= 3 [ set hard-brakes hard-brakes + 1 ]
end
```

Add at the end of the tab the two procedures every mechanism will fill in, empty for now:

*Code tab — at the end*

```netlogo
;;; listening and telling: one way per value of TALK

to listen  ; car procedure
end

to tell  ; car procedure
end
```

### 1.3 A measuring instrument

A monitor shows one tick; you need averages over many ticks and many runs. Add this observer procedure at the end of the tab. It is a tool for the lab, not part of the model:

*Code tab — at the end*

```netlogo
to measure [ runs ]  ; observer procedure: RUNS runs of 800 ticks, averaged
  let hb 0
  let ms 0
  let sp 0
  repeat runs [
    setup
    repeat 800 [ go  set hb hb + hard-brakes  set ms ms + sent  set sp sp + mean [ speed ] of cars ]
  ]
  let n runs * 800
  print (word talk ": " precision (hb / n) 2 " hard brakes / tick, "
    precision (ms / n) 1 " messages / tick, mean speed " precision (sp / n) 2)
end
```

Press **Check** (desktop) or **Recompile Code** (Web), set `talk` to `none`, then type in the Command Center:

*Command Center*

```netlogo
observer> measure 10
none: 0.88 hard brakes / tick, 0 messages / tick, mean speed 2.02
```

Ten runs of 800 ticks take a second on the desktop and about five seconds in NetLogo Web. Your numbers will differ a little; they should be close to these, because with `talk` on `none` the model is lab 1 exactly. This line is your **baseline**: every mechanism of the lab is compared with it.

![The city-talks interface in NetLogo Web: setup and go buttons, the sliders of lab 1, the talk chooser, talk-range, p-loss and evaporation sliders, the mean speed plot, five monitors, and the ring road with cars, yellow message arcs and a blue radio band](img/td2-interface.png)

Figure 1. The finished model, `talk` on `broadcast`, after 200 ticks. Your layout may differ; the names may not. The sliders `p-loss` and `evaporation` and the monitor `ambulance speed` come in sections 2 to 5.

## 2 Through the environment · 30 min

The first three mechanisms send no message at all. The information goes through the world: a colour, a mark on a cell, a list everybody can read.

### 2.1 Signals: brake lights

`recolor` already makes a stopped car red. That colour is a **signal**: the car changes its own visible state, and whoever looks reads it. Nobody is addressed, nothing is acknowledged. The only new code is on the listening side — a car looks for the next car up to `talk-range` cells ahead, and if it is red, it does not drive faster than 2.

*Code tab — in listen, before end*

```netlogo
  if talk = "brake lights" [ watch-brake-lights ]
```

*Code tab — at the end*

```netlogo
to watch-brake-lights  ; signal: is the next car, up to TALK-RANGE cells ahead, showing red?
  let d 1
  while [ d <= talk-range and not any? cars-on patch-ahead d ] [ set d d + 1 ]
  if d <= talk-range and [ color ] of one-of cars-on patch-ahead d = red [ set advice min list advice 2 ]
end
```

There is nothing to add to `tell`: showing red *is* the telling. Set `talk` to `brake lights`, **setup**, **go**. A car that slowed down because of what it heard gets a turquoise cell under it.

![The road with talk on brake lights: yellow and red cars, turquoise cells under the cars that slowed down because the car ahead was red](img/td2-brake-lights.gif)

Figure 2. `brake lights`, cells 0–59. Turquoise: a car that slowed down because of what it saw.

Measure it: `measure 10` in the Command Center. Expect almost no change (about 0.8 against 0.86–0.88): only the car right behind looks, and it already sees most of what the signal tells it. The news travels one car back.

### 2.2 Stigmergy: marks on the road

A stopped car writes on the road; the mark fades. Cars that pass later read it — up to `talk-range` cells ahead. This is **stigmergy**: agents coordinate through traces they leave in the environment, like termites building a nest or ants laying pheromone. One widget:

| Widget | Name | Settings |
| --- | --- | --- |
| Slider | `evaporation` | min 0, increment 0.05, max 1, value 0.2 |

A patch variable, below the `globals` line:

*Code tab — below globals*

```netlogo
patches-own [ warning ]                 ; a mark left on the road; it evaporates
```

One line in `listen`, one line in `tell`:

*Code tab — in listen, before end*

```netlogo
  if talk = "marks"        [ smell-marks ]
```

*Code tab — in tell, before end*

```netlogo
  if talk = "marks"      and speed = 0 [ set warning 1 ]                         ; write on the road
```

The reader, and the environment that makes the marks fade:

*Code tab — at the end*

```netlogo
to smell-marks  ; stigmergy: a fresh mark on the road, up to TALK-RANGE cells ahead
  let road-ahead patch-set map [ d -> patch-ahead d ] (range 1 (talk-range + 1))
  if any? road-ahead with [ warning > 0.3 ] [ set advice min list advice 2 ]
end

;;; the environment

to update-environment  ; marks evaporate
  ask patches with [ warning > 0 ] [
    set warning warning * (1 - evaporation)
    if warning < 0.05 [ set warning 0 ]
    set pcolor ifelse-value (warning > 0) [ orange - 4.5 + 2 * warning ] [ gray - 3 ]
  ]
end
```

And in `go`, the environment acts once per tick, just before `tick`:

*Code tab — in go, replaces tick*

```netlogo
  update-environment
  tick
```

![The road with talk on marks: an orange stain on the road behind a stopped car, fading to the left](img/td2-marks.gif)

Figure 3. `marks`. Orange: the marks; the darker, the older. They stay where the jam *was*, and a jam moves backwards — so the mark is often found just in time.

`measure 10`: about 0.36 hard brakes per tick, **less than half the baseline**, for zero messages. Then move `evaporation` to 0.05 and to 0.8 and measure again: what is the best lifetime for a mark?

### 2.3 A blackboard: one shared memory

Every stopped car posts its position and the tick on a board that every car can read. A **blackboard** is the simplest shared memory — and a single point of failure. Replace the `globals` line, and empty the board in `setup`:

*Code tab — replaces globals*

```netlogo
globals [ board  sent  hard-brakes ]    ; the blackboard; messages sent and hard brakes this tick
```

*Code tab — in setup, replaces clear-all*

```netlogo
  clear-all
  set board []
```

*Code tab — in listen, before end*

```netlogo
  if talk = "blackboard"   [ read-board ]
```

*Code tab — in tell, before end*

```netlogo
  if talk = "blackboard" and speed = 0 [ set board lput (list pxcor ticks) board ]
```

*Code tab — at the end*

```netlogo
to read-board  ; blackboard: has a stopped car been posted less than TALK-RANGE cells ahead?
  let near filter [ note -> distance-ahead (first note) <= talk-range ] board
  if not empty? near [ set advice min list advice 2 ]
end

to-report distance-ahead [ x ]  ; turtle reporter: cells from me to column x, driving east
  report (x - pxcor) mod world-width
end
```

`distance-ahead` counts cells forward around the ring: a car at cell 95 is 7 cells behind cell 2, not 93 cells ahead of it. Old notes must leave the board, or a car would brake for a jam that dissolved long ago. Replace `update-environment`:

*Code tab — replaces update-environment*

```netlogo
to update-environment  ; marks evaporate, old notes leave the board
  ask patches with [ warning > 0 ] [
    set warning warning * (1 - evaporation)
    if warning < 0.05 [ set warning 0 ]
    set pcolor ifelse-value (warning > 0) [ orange - 4.5 + 2 * warning ] [ gray - 3 ]
  ]
  set board filter [ note -> ticks - last note < 2 ] board
  ask patches with [ pycor = 2 ] [ set pcolor black ]
  foreach board [ note -> ask patch (first note) 2 [ set pcolor violet ] ]
end
```

![The road with talk on blackboard: violet cells above the road where stopped cars are posted, turquoise cells under the cars that read the board](img/td2-blackboard.gif)

Figure 4. `blackboard`. Violet, above the road: the notes on the board. Turquoise, below: the cars that slowed down because of a note.

Measure all four values of `talk` you have. Your Command Center should look like this:

![The Command Center after four measurements: none 0.86, brake lights 0.78, marks 0.36, blackboard 0.38 hard brakes per tick, 0 messages per tick each, mean speed about 2](img/td2-measure-environment.png)

Figure 5. Ten runs of 800 ticks each, 25 cars, `p-brake` 0.2, `talk-range` 15. Marks and the blackboard halve the hard brakes without one message. The mean speed does not move: section 8 asks why.

## 3 Messages · 30 min

Now the agents talk directly. A message has a **performative** (what kind of act it is: `inform`, `request`…), a **sender** and a **content**. Each agent has a **mailbox**; a message dropped there at tick *t* is read at tick *t* + 1, and the receiver decides what it means.

### 3.1 Mailboxes

One widget, for later: messages can get lost.

| Widget | Name | Settings |
| --- | --- | --- |
| Slider | `p-loss` | min 0, increment 0.05, max 1, value 0 |

A link breed, to draw the messages sent during a tick, below `breed [ cars car ]`, and a mailbox for every agent — cars and the light — below `globals`:

*Code tab — below breed [ cars car ]*

```netlogo
directed-link-breed [ msgs msg ]        ; drawing only: a message sent this tick
```

*Code tab — below globals*

```netlogo
turtles-own [ inbox ]                   ; every agent has a mailbox: a list of messages
```

Every car starts with an empty mailbox. In `setup`, inside `sprout-cars`:

*Code tab — in setup, replaces set color white*

```netlogo
      set color white
      set inbox []
```

In `go`, the drawn messages of the last tick disappear:

*Code tab — in go, replaces set hard-brakes 0*

```netlogo
  set hard-brakes 0
  ask msgs [ die ]                                 ; drawing only: last tick's messages
```

The cars read their mail when one of the four message-based values is chosen:

*Code tab — in listen, before end*

```netlogo
  if member? talk [ "unicast" "broadcast" "subscribe" "request" ] [ read-mail ]
```

And the messaging layer itself. A message is a list of three items, `(list performative sender content)`; three reporters read it, so that the rest of the code never writes `item 0`:

*Code tab — at the end*

```netlogo
;;; messages: (list performative sender content)

to send [ performative receiver content ]  ; turtle procedure: drop a message in the receiver's mailbox
  set sent sent + 1
  if random-float 1 < p-loss [ stop ]                 ; lost on the way
  let m (list performative self content)
  ask receiver [ set inbox lput m inbox ]             ; the receiver decides later what to do with it
  create-msg-to receiver [ set color yellow  set shape "arc"  set thickness 0.12 ]
end

to-report performative-of [ m ]  report item 0 m  end
to-report sender-of [ m ]  report item 1 m  end
to-report content-of [ m ]  report item 2 m  end

to read-mail  ; car procedure: handle the messages received last tick, then empty the mailbox
  foreach inbox [ m -> handle m ]
  set inbox []
end

to handle [ m ]  ; car procedure: what each message means for me
  let c content-of m
end
```

`handle` does nothing yet: each mechanism adds one line to it. The yellow arcs of the figures use a curved link shape called `arc`. On the desktop, create it once: **Tools › Link Shapes Editor › New**, name `arc`, curviness `1`, **OK**. NetLogo Web has no shape editor: there, delete `set shape "arc"` from `send` and the messages are drawn as straight lines along the road — the model behaves the same.

Check the mailboxes by hand, from the Command Center. Car 0 sends one message to car 1:

*Command Center*

```netlogo
observer> setup
observer> ask car 0 [ send "inform" car 1 (list "hello" 42) ]
observer> show [ inbox ] of car 1
observer: [["inform" (car 0) ["hello" 42]]]
observer> show sent
observer: 1
```

![The Command Center showing the inbox of car 1 with one inform message from car 0, and sent equal to 1](img/td2-inbox.png)

Figure 6. A real mailbox. Car 1 has not *done* anything: it will decide what `hello` means when it reads its mail.

In NetLogo, `ask car 1 [ set speed 0 ]` would also work, and much more simply. It would be mind control: car 0's code running inside car 1. A multi-agent system chooses not to do that. Agents are **told**, never forced; `send` only drops a list in a mailbox.

### 3.2 Unicast: tell the car behind

A car that slows down tells the first car behind it, up to `talk-range` cells back, its new speed. The receiver does not drive faster than that speed plus one: cooperative cruise control.

*Code tab — in tell, before end*

```netlogo
  if talk = "unicast"    and speed < last-speed [
    let f follower
    if f != nobody [ send "inform" f (list "braking" speed) ]
  ]
```

*Code tab — at the end*

```netlogo
to-report follower  ; car reporter: the first car behind me, up to TALK-RANGE cells back
  let d 1
  while [ d <= talk-range and not any? cars-on patch-ahead (- d) ] [ set d d + 1 ]
  report ifelse-value (d <= talk-range) [ one-of cars-on patch-ahead (- d) ] [ nobody ]
end
```

*Code tab — in handle, before end*

```netlogo
  if first c = "braking" [ set advice min list advice (item 1 c + 1) ]          ; unicast, from the car ahead
```

Set `talk` to `unicast`, then look into one real mailbox after a few ticks (at the first tick every car starts from 0, so nobody slows down and nobody talks):

*Command Center*

```netlogo
observer> setup repeat 5 [ go ]
observer> show [ inbox ] of one-of cars with [ not empty? inbox ]
observer: [["inform" (car 4) ["braking" 1]]]
```

![The Command Center showing a car's inbox after one tick of unicast: an inform from another car with content braking 0](img/td2-unicast-inbox.png)

Figure 7. After five ticks of `unicast`: this car has been told that the car ahead of it has slowed down. It will read it at the next tick. Your car numbers and speeds will differ.

![The road with talk on unicast: yellow arcs from a car to the car behind it, turquoise cells under the cars that listened](img/td2-unicast.gif)

Figure 8. `unicast`. A yellow arc is a message sent during this tick, from a car to the car behind. The news travels backwards car by car, one tick per car.

### 3.3 Broadcast: everyone within range

A car that has just stopped tells *every* car within `talk-range` where the jam is. Each receiver checks whether it concerns it: a jam ahead of it, within range. Real cars do this: V2X cooperative awareness messages, broadcast 1 to 10 times per second (ETSI EN 302 637-2). First line of `tell`:

*Code tab — first line of tell*

```netlogo
  let just-stopped? speed = 0 and last-speed > 0
```

*Code tab — in tell, before end*

```netlogo
  if talk = "broadcast"  and just-stopped? [ broadcast "inform" (list "jam" pxcor) ]
```

*Code tab — at the end*

```netlogo
to broadcast [ performative content ]  ; car procedure: one message to every car within TALK-RANGE
  foreach sort other cars in-radius talk-range [ c -> send performative c content ]
  ask patches with [ pycor = 1 and distance myself <= talk-range ] [ set pcolor sky - 2 ]   ; drawing only
end
```

*Code tab — in handle, before end*

```netlogo
  if first c = "jam" and (distance-ahead item 1 c) <= talk-range [ set advice min list advice 2 ]   ; broadcast
```

![The road with talk on broadcast: blue bands above the road show the radio range of each car that just stopped, many yellow arcs go from it to the cars around](img/td2-broadcast.gif)

Figure 9. `broadcast`. Blue band: the radio range of a car that just stopped. Every car in the band receives the message, including the cars ahead, for which it is useless.

Measure both:

![The Command Center after two measurements: unicast 0.55 hard brakes per tick and 6.3 messages per tick, broadcast 0.44 hard brakes per tick and 22.9 messages per tick](img/td2-measure-messages.png)

Figure 10. Broadcast avoids a few more hard brakes than unicast, for almost four times the messages.

### 3.4 Messages get lost

Move `p-loss` to 0.5: half the messages vanish in `send`, after being counted. Does communication still help? Measure `unicast` and `broadcast` at `p-loss` 0, 0.5 and 1, in one command:

*Command Center*

```netlogo
observer> foreach [ "unicast" "broadcast" ] [ t -> set talk t foreach [ 0 0.5 1 ] [ p -> set p-loss p type (word "p-loss " p " -> ") measure 10 ] ] set p-loss 0
```

![The Command Center after six measurements: hard brakes rise with p-loss, from 0.57 to 0.83 for unicast and from 0.38 to 0.84 for broadcast](img/td2-measure-ploss.png)

Figure 11. More loss, less benefit — smoothly. At `p-loss` 1 the model is back to lab 1, within the noise. No crash ever: messages only *advise*; rule 2 still sees the car ahead.

Notice the messages per tick of `broadcast`: they *grow* with the loss. Section 8 asks why.

## 4 Publish / subscribe: the light talks to whoever asked · 20 min

The light knows something no car can see: when it will change. Cars that approach it **subscribe**; the light **publishes** its phase and the tick of its next switch to its subscribers only; cars that have passed it **cancel**. With that, a car that would arrive on red slows down early and arrives on green instead of stopping: Green Light Optimal Speed Advisory (GLOSA).

A subscription is a link from the light to the car. Below the `msgs` breed:

*Code tab — below directed-link-breed [ msgs msg ]*

```netlogo
directed-link-breed [ subscriptions subscription ]   ; light -> car: "tell me when you change"
```

Two new car variables, what the light said:

*Code tab — replaces cars-own*

```netlogo
cars-own [ speed  last-speed  advice  light-phase  switch-at ]
```

Both protocols need a light, whatever the switch says, and the light needs a mailbox. In `setup`, replace the `if traffic-light? [ … ]` block of lab 1:

*Code tab — in setup, replaces the traffic-light block*

```netlogo
  if traffic-light? or talk = "subscribe" or talk = "request" [
    ask patch 50 0 [
      sprout-lights 1 [ set shape "circle"  set color green  set inbox [] ]
    ]
  ]
```

The light now has a behaviour of its own. In `go`, replace its line:

*Code tab — in go, replaces ask lights [ if ticks mod light-period = 0 [ toggle ] ]*

```netlogo
  ask lights [ act-light ]
```

The car side: listen, tell, handle.

*Code tab — in listen, before end*

```netlogo
  if talk = "subscribe"    [ follow-light-advice ]
```

*Code tab — in tell, before end*

```netlogo
  if talk = "subscribe" [ manage-subscription ]
```

*Code tab — in handle, before end*

```netlogo
  if first c = "phase" [ set light-phase item 1 c  set switch-at item 2 c ]     ; published by the light
```

*Code tab — at the end*

```netlogo
to manage-subscription  ; car procedure: subscribe to the light when it is near, cancel once past it
  let l one-of lights
  let d distance-ahead [ pxcor ] of l
  if d > 0 and d <= talk-range and not in-subscription-neighbor? l [ send "subscribe" l (list "phase") ]
  if (d = 0 or d > talk-range) and in-subscription-neighbor? l [ send "cancel" l (list "phase")  set light-phase 0 ]
end

to follow-light-advice  ; GLOSA: the light will still be red when I get there, so arrive later instead of stopping
  if light-phase = red and switch-at > ticks [
    let d distance-ahead [ pxcor ] of one-of lights
    set advice min list advice max list 1 floor (d / (switch-at - ticks))
  ]
end
```

The light side: read the mail, switch, publish.

*Code tab — at the end*

```netlogo
;;; the traffic light: a timer, a mailbox, and the participant side of the protocols

to act-light  ; light procedure: read the mail, then switch
  foreach inbox [ m -> light-handle m ]
  set inbox []
  if ticks mod light-period = 0 [ toggle  publish ]
end

to light-handle [ m ]  ; light procedure
  let p performative-of m
  let s sender-of m
  if p = "subscribe" [ create-subscription-to s [ set color lime  set shape "arc"  set thickness 0.12 ]  send "inform" s (list "phase" color next-switch) ]
  if p = "cancel" [ let l out-subscription-to s  if l != nobody [ ask l [ die ] ] ]
end

to publish  ; light procedure: tell every subscriber my phase and when it ends
  foreach sort out-subscription-neighbors [ c -> send "inform" c (list "phase" color next-switch) ]
end

to-report next-switch  ; light reporter: the tick of the next change
  report ticks + light-period - ticks mod light-period
end
```

![The road with talk on subscribe: the light at cell 50, green arcs from the light to the cars that subscribed, a queue of red cars behind it](img/td2-subscribe.gif)

Figure 12. `subscribe`. Green arcs: the subscriptions, from the light to the cars within `talk-range` before it. A subscribed car that cannot pass before the red slows down early instead of joining the queue.

Compare with the light on and no communication:

*Command Center*

```netlogo
observer> set traffic-light? true set talk "none" measure 10
observer> set talk "subscribe" measure 10
```

![The Command Center: with the light on, none gives 0.46 hard brakes per tick and mean speed 1.1, subscribe gives 0.3 hard brakes per tick, 1.1 messages per tick and mean speed 1.09](img/td2-measure-subscribe.png)

Figure 13. With the light on, publish/subscribe removes about a third of the hard brakes for about one message per tick — twenty times fewer than broadcast. Only the cars that asked are told.

## 5 A protocol: the ambulance and the light · 25 min

The messages so far are single `inform`s. A **protocol** is a conversation with rules: which message may follow which. FIPA-Request has two roles: the *initiator* asks the *participant* to act; the participant answers `agree` or `refuse`; after an `agree`, it reports `inform` (done) or `failure`.

Here one car is an ambulance (blue). Within `talk-range` of the light, it sends `request` (green). The light answers `agree`, turns green and **holds** green until the ambulance has passed, then sends `inform` (done) and returns to its cycle. A light that already holds green for someone answers `refuse`.

New variables: the ambulance's state in the conversation and its odometer; the light's commitment:

*Code tab — replaces cars-own*

```netlogo
cars-own [ speed  last-speed  advice  odometer  ambulance?  light-phase  switch-at  state ]
lights-own [ hold?  requester ]
```

In `setup`, every car starts idle and not an ambulance, the light starts without a commitment, and with `talk` on `request` one car becomes the ambulance:

*Code tab — in setup, replaces set inbox [] of the cars*

```netlogo
      set inbox []
      set ambulance? false
      set state "idle"
```

*Code tab — in setup, replaces the sprout-lights line*

```netlogo
      sprout-lights 1 [ set shape "circle"  set color green  set inbox []  set hold? false ]
```

*Code tab — in setup, before reset-ticks*

```netlogo
  if talk = "request" [ ask one-of cars [ set ambulance? true  set color sky ] ]
```

In `go`, count the distance driven:

*Code tab — in go, replaces ask cars [ fd speed  recolor ]*

```netlogo
  ask cars [ fd speed  set odometer odometer + speed  recolor ]   ; ...then every car moves...
```

The ambulance stays blue:

*Code tab — replaces recolor*

```netlogo
to recolor  ; car procedure: red when stopped, yellow when slowed down, white at full speed
  if ambulance? [ stop ]
  ifelse speed = 0
    [ set color red ]
    [ ifelse speed < max-speed [ set color yellow ] [ set color white ] ]
end
```

The initiator side — tell, handle, and the request itself:

*Code tab — in tell, before end*

```netlogo
  if talk = "request" and ambulance? [ ask-for-green ]
```

*Code tab — in handle, before end*

```netlogo
  if performative-of m = "agree"  [ set state "agreed" ]                        ; answers to my request
  if performative-of m = "refuse" [ set state "idle" ]
  if performative-of m = "inform" and first c = "done" [ set state "idle" ]
```

*Code tab — at the end*

```netlogo
to ask-for-green  ; ambulance procedure: the initiator of a FIPA-request
  let l one-of lights
  let d distance-ahead [ pxcor ] of l
  if state = "idle" and d > 0 and d <= talk-range [ send "request" l (list "green")  set state "waiting" ]
  if d > talk-range [ set state "idle" ]           ; past the light: the conversation is over
end

to-report ambulance-speed  ; mean speed of the ambulance since setup (0 when there is none)
  let a cars with [ ambulance? ]
  report ifelse-value (any? a and ticks > 0) [ [ odometer ] of one-of a / ticks ] [ 0 ]
end
```

The participant side — the light handles requests, and keeps its word:

*Code tab — replaces light-handle*

```netlogo
to light-handle [ m ]  ; light procedure
  let p performative-of m
  let s sender-of m
  if p = "subscribe" [ create-subscription-to s [ set color lime  set shape "arc"  set thickness 0.12 ]  send "inform" s (list "phase" color next-switch) ]
  if p = "cancel" [ let l out-subscription-to s  if l != nobody [ ask l [ die ] ] ]
  if p = "request" [
    ifelse hold?
      [ send "refuse" s (list "green" "busy") ]
      [ send "agree" s (list "green")  set hold? true  set requester s  set color green  publish ]
  ]
end
```

*Code tab — replaces act-light*

```netlogo
to act-light  ; light procedure: read the mail, then switch -- unless holding green for an ambulance
  foreach inbox [ m -> light-handle m ]
  set inbox []
  ifelse hold?
    [ if [ distance-ahead [ pxcor ] of myself ] of requester > talk-range [   ; the ambulance has passed
        send "inform" requester (list "done")
        set hold? false ] ]
    [ if ticks mod light-period = 0 [ toggle  publish ] ]
end
```

One monitor:

| Widget | Name | Settings |
| --- | --- | --- |
| Monitor | `ambulance speed` | reporter `ambulance-speed`, 2 decimal places |

Your Code tab should now match [city-talks.nlogo](files/session3/city-talks.nlogo), plus `measure`.

![The road with talk on request: the blue ambulance approaches the light, a yellow arc goes from the ambulance to the light and back, the light stays green while the ambulance passes](img/td2-request.gif)

Figure 14. `request`, cells 20–70 around the light. The blue car is the ambulance; the yellow arcs are the request, the agree, and later the inform-done.

### 5.1 Watch the conversation

To see the protocol tick by tick, add a temporary trace in `send`, just before `ask receiver`:

*Code tab — in send, before ask receiver (temporary)*

```netlogo
  if talk = "request" [ print (word "tick " ticks ": " self " -> " receiver "  " performative " " content) ]
```

*Command Center*

```netlogo
observer> set talk "request" setup repeat 60 [ go ]
```

![The Command Center trace of one conversation: the ambulance sends request green to the light, the light answers agree green the next tick, and some ticks later inform done](img/td2-request-trace.png)

Figure 15. One real conversation: `request` at one tick, `agree` at the next — told at *t*, heard at *t* + 1 — and `inform done` once the ambulance is more than `talk-range` cells past the light. Then it starts again on the next lap.

Delete the trace line when you have read one conversation.

### 5.2 Measure it

![The interface with talk on request and the light on: the blue ambulance right before the light, which is held green, and the ambulance speed monitor at 1.35](img/td2-interface-request.png)

Figure 16. `request` with the light on, after 120 ticks: the blue ambulance reaches the light, held green for it, while a red queue waits behind the previous red phase.

*Command Center*

```netlogo
observer> set traffic-light? true set talk "request" measure 10
observer> let a 0 repeat 10 [ setup repeat 800 [ go ] set a a + ambulance-speed ] show precision (a / 10) 2
```

![The Command Center: request gives mean speed 1.43 and about 0 messages per tick, and the ambulance speed averages 1.42](img/td2-measure-request.png)

Figure 17. With the light on and no communication, every car drives at about 1.1 cells per tick (section 4). With the protocol, the ambulance drives at about 1.4 — and so does everybody else, since the light now stays green longer. The cost: a few messages per lap, 0.04 per tick. On a real crossing, the cross street would pay.

## 6 One table · 15 min

Put the numbers together. With `p-loss` 0, `number-of-cars` 25, `p-brake` 0.2, `talk-range` 15:

*Command Center*

```netlogo
observer> set p-loss 0 set traffic-light? false foreach [ "none" "brake lights" "marks" "blackboard" "unicast" "broadcast" ] [ t -> set talk t measure 10 ]
observer> set traffic-light? true foreach [ "none" "subscribe" "request" ] [ t -> set talk t measure 10 ]
```

Copy the lines into `results.csv`, one row per value of `talk`:

*lab2/results.csv*

```
talk,light,hard_brakes_per_tick,messages_per_tick,mean_speed
none,off,,,
brake lights,off,,,
marks,off,,,
blackboard,off,,,
unicast,off,,,
broadcast,off,,,
none,on,,,
subscribe,on,,,
request,on,,,
```

For reference, ten runs of 800 ticks in NetLogo Web gave:

| `talk` | light | who is addressed | hard brakes / tick | messages / tick | mean speed |
| --- | --- | --- | --- | --- | --- |
| `none` | off | nobody | 0.88 | 0 | 2.02 |
| `brake lights` | off | whoever looks | 0.80 | 0 | 2.03 |
| `marks` | off | whoever passes | 0.36 | 0 | 1.95 |
| `blackboard` | off | everybody | 0.37 | 0 | 1.99 |
| `unicast` | off | one car | 0.55 | 6.4 | 2.00 |
| `broadcast` | off | all in range | 0.43 | 23.8 | 2.01 |
| `none` | on | nobody | 0.46 | 0 | 1.10 |
| `subscribe` | on | the subscribers | 0.32 | 1.1 | 1.09 |
| `request` | on | the light | — | 0.04 | 1.43 (ambulance 1.42) |

## 7 Going further · if you have time

Three changes to try, from the last slide of the lecture. Each one is a few lines; write what happened in the README.

1. **Ask instead of waiting to be told.** Add a value `"query"` to the chooser. A car within `talk-range` of the light that has no `light-phase` yet sends `query-ref` with content `(list "phase")`; the light answers with the same `inform` as `publish`. Reuse `follow-light-advice`. How many messages per tick, compared with `subscribe`?

2. **A deadline.** With `p-loss` 0.5, the `agree` can be lost and the ambulance stays `"waiting"` until it passes the light. Give it a car variable `asked-at`; in `ask-for-green`, if it is still waiting 3 ticks after asking, it asks again. Does the ambulance speed come back?

3. **Two ambulances.** In `setup`, make two cars ambulances (`ask n-of 2 cars [ … ]`). The light refuses the second one while it holds green for the first. What does the refused ambulance do next, and what does it cost in messages per tick? How would you fix it — a queue of requests in the light, or a negotiation?

## 8 Questions to answer in the README · 10 min

*lab2/README.md*

```
# Lab 2 — Agents that talk (NetLogo)

Names:

## Results

The table of section 6 (results.csv), with the parameter values.

## Questions

1. Which ways of communicating reduced the hard brakes the most, and what did
   each cost in messages per tick? Rank them by benefit per message.
2. Brake lights barely help, marks help a lot. Both send zero messages: what
   is the difference in how far, and how long, the information travels?
3. The mean speed is about 2.0 in every row without a light. Why does talking
   make driving smoother but not faster?
4. Unicast against broadcast: benefit, cost, robustness to p-loss. Why do
   lost messages never cause a crash in this model?
5. Why do the messages per tick of broadcast grow when p-loss grows?
6. Write the conversation you traced in section 5.1, tick by tick. What would
   happen if the agree were lost? (Exercise 2 of section 7 if you did it.)
7. send drops a list in a mailbox; ask f [ set speed 0 ] would be shorter.
   Why does a multi-agent system not do that?
```

> Write what you measured, with the parameter values. If a number does not look like the table of section 6, say so; an honest odd result is worth more than a copied one.

## Before you leave the room

Show me, on your screen:

- your model running with `talk` on `broadcast` and `p-loss` at 0.5: yellow arcs, blue bands, turquoise listeners;

- the ambulance crossing the light with `talk` on `request`, and its trace;

- `results.csv`, filled in;

- the answers in `README.md` — a few lines each.

Then put `city-talks.nlogo` (or `.nlogox`), `results.csv` and `README.md` in one folder and hand it in. The practical exam of 24–25 November may ask you to add a way of talking to a model you have never seen: what is assessed is that you can say who is told what, when it is heard, and what it costs.

## What comes next

**Coordination and negotiation.** Today the agents shared what they know, and the ambulance asked for something. The next lecture makes agents *decide together*: the Contract Net protocol, auctions, voting — taxis bidding for travellers.

**The same road, in Python.** Lab 3 rebuilds the road with Mesa 3: the four rules as a `step` method, the mailbox as a Python list, `measure` as `mesa.batch_run`. Keep `results.csv`: the Mesa model must reproduce it.

## If something refuses

| What you see | What to do |
| --- | --- |
| `Nothing named TALK has been defined.` (or `TALK-RANGE`, `P-LOSS`, `EVAPORATION`) | The widget is missing, or its **Global variable** field is spelled differently. |
| `Nothing named LISTEN has been defined.` (or `TELL`, `UPDATE-ENVIRONMENT`, `READ-MAIL`, `ACT-LIGHT`…) | You changed a call before adding the procedure. Add it from the section that introduces it. |
| `Nothing named ADVICE has been defined.` (or `INBOX`, `WARNING`, `LIGHT-PHASE`, `STATE`…) | The variable is missing from `cars-own`, `turtles-own`, `patches-own` or `lights-own`. Compare your declarations with the top of `city-talks.nlogo`. |
| `FILTER expected input to be a list but got the number 0 instead.` (or `LPUT …`) | `set board []` is missing from `setup` (section 2.3): a global starts at 0, not at an empty list. |
| `FOREACH expected input to be a list but got the number 0 instead.` | A mailbox was never emptied: `set inbox []` is missing in `sprout-cars` (section 3.1) or in `sprout-lights` (section 4). |
| `OF expected input to be an agent or agentset but got NOBODY instead.` with `subscribe` or `request` | There is no light: replace the `if traffic-light? [` line of `setup` as in section 4, then **setup** again. |
| The messages are not drawn, or drawn as straight lines | The link shape `arc` does not exist: create it (section 3.1) or delete `set shape "arc"`. It changes nothing to the results. |
| `measure` prints nothing | Open the Command Center (desktop: bottom of the Interface tab; Web: the panel of that name) and type `measure 10` with the context set to **observer**. In NetLogo Web it takes a few seconds per value of `talk`. |
| The ambulance is never blue | `if ambulance? [ stop ]` is missing at the top of `recolor` (section 5): every tick repaints it. |
| Every number is the same for every value of `talk` | You did not press **setup** after changing `talk`, or `measure` uses an old model: press **Check** / **Recompile Code** first. `measure` calls `setup` itself. |
