# Lab 2 — Agents that talk (NetLogo)

Names:

## Results

Model: `city-talks.nlogo` (lab 1 model extended), NetLogo 7.0.4 desktop.

Parameters, unless stated otherwise: `number-of-cars` 25, `max-speed` 5, `p-brake` 0.2, `talk-range` 15, `evaporation` 0.2, `p-loss` 0, `light-period` 30. Each line is `measure 10`: 10 runs of 800 ticks, averaged.

| `talk` | light | who is addressed | hard brakes / tick | messages / tick | mean speed |
| --- | --- | --- | ---: | ---: | ---: |
| `none` | off | nobody | 0.84 | 0 | 2.00 |
| `brake lights` | off | whoever looks | 0.77 | 0 | 2.03 |
| `marks` | off | whoever passes | 0.36 | 0 | 1.95 |
| `blackboard` | off | everybody | 0.36 | 0 | 1.98 |
| `unicast` | off | one car | 0.57 | 6.4 | 2.00 |
| `broadcast` | off | all in range | 0.43 | 23.4 | 2.00 |
| `none` | on | nobody | 0.46 | 0 | 1.11 |
| `subscribe` | on | the subscribers | 0.32 | 1.1 | 1.09 |
| `request` | on | the light | 0.64 | 0.0 (≈ 0.04) | 1.39 (ambulance 1.47) |

`measure` prints messages per tick with one decimal, so `request` shows `0`. The real value is about 0.04: three messages per lap (`request`, `agree`, `inform done`), and the ambulance drives a 100-cell lap at 1.47 cells per tick, so one lap takes about 68 ticks, and 3 / 68 ≈ 0.044.

The hard brakes of `request` (0.64) are higher than those of `none` with the light (0.46). The reference table gives no value for this row, so there is nothing to compare with. A likely explanation: because the light holds green for the ambulance, the whole road drives faster (1.39 against 1.11). Faster cars that then meet the next red light, or the queue it leaves behind, have to brake harder.

The baseline (`none`, light off) was measured twice: 0.83 and 0.84 hard brakes per tick, mean speed 2.01 and 2.00. The reference table gives 0.88 and 2.02; the difference is within run-to-run noise.

### Lifetime of a mark (`talk` = `marks`)

| `evaporation` | hard brakes / tick | mean speed | ticks a mark stays readable (`warning` > 0.3) |
| ---: | ---: | ---: | ---: |
| 0.05 | 0.13 | 1.68 | about 23 |
| 0.2 | 0.36 | 1.95 | about 5 |
| 0.8 | 0.89 | 2.01 | 0 |

At 0.8 a mark written at 1 is already down to 0.2 when the tick ends, below the reading threshold of 0.3, so no car ever reads it: the result is the baseline. At 0.05 the marks outlive the jams that wrote them: almost no hard brakes, but cars slow down for jams that are gone and the mean speed drops to 1.68. At 0.2 a mark lives about as long as the jam it reports. The best lifetime for a piece of information is about as long as it stays true.

### Robustness to message loss

| `talk` | `p-loss` | hard brakes / tick | messages / tick | mean speed |
| --- | ---: | ---: | ---: | ---: |
| `unicast` | 0 | 0.59 | 6.4 | 2.00 |
| `unicast` | 0.5 | 0.72 | 6.0 | 2.01 |
| `unicast` | 1 | 0.88 | 5.7 | 2.02 |
| `broadcast` | 0 | 0.40 | 25.1 | 1.98 |
| `broadcast` | 0.5 | 0.54 | 26.9 | 1.99 |
| `broadcast` | 1 | 0.87 | 30.4 | 2.03 |

The `p-loss` 0 rows were measured again in this sweep, so they differ a little from the main table (0.59 vs 0.57 for unicast, 25.1 vs 23.4 messages for broadcast): that is run-to-run noise. At `p-loss` 1 both are back to the baseline (0.84–0.88), as expected: every message is lost and the model is lab 1 again.

## Questions

**1. Which ways of communicating reduced the hard brakes the most, and what did each cost in messages per tick? Rank them by benefit per message.**

Without the light, against the baseline of 0.84 hard brakes per tick:

| `talk` | hard brakes avoided / tick | messages / tick | hard brakes avoided per message |
| --- | ---: | ---: | ---: |
| `marks` | 0.48 (−57 %) | 0 | no messages |
| `blackboard` | 0.48 (−57 %) | 0 | no messages |
| `brake lights` | 0.07 (−8 %) | 0 | no messages |
| `unicast` | 0.27 (−32 %) | 6.4 | 0.042 |
| `broadcast` | 0.41 (−49 %) | 23.4 | 0.018 |

With the light on, against its own baseline of 0.46 hard brakes per tick:

| `talk` | hard brakes avoided / tick | messages / tick | hard brakes avoided per message |
| --- | ---: | ---: | ---: |
| `subscribe` | 0.14 (−30 %) | 1.1 | 0.127 |

By benefit per message: `marks` and `blackboard` first (the most benefit, and the environment carries the information for free), then `brake lights` (free but almost useless). Among the message-based mechanisms, `subscribe` is by far the most efficient: 0.127 hard brakes avoided per message, three times unicast (0.042) and seven times broadcast (0.018). Only the cars that asked, the ones within 15 cells before the light, are told, and only when something changes. Then come `unicast`, then `broadcast`.

`request` is not about hard brakes: its goal is the ambulance's speed. For about 0.04 messages per tick, the ambulance drives at 1.47 cells per tick against about 1.1 for every car with the light and no communication, and the mean speed of the whole road rises to 1.39, because the light stays green longer. It is the cheapest mechanism by far, but it does not reduce hard brakes; they rise to 0.64 (see the note under the results table). On a real crossing, the cross street would pay for the extra green. Broadcast avoids the most hard brakes of the message-based mechanisms, but each message is worth less than half a unicast message. "Zero messages" does not mean free, though: the blackboard is a shared memory that every car must be able to read and write, and a single point of failure.

**2. Brake lights barely help, marks help a lot. Both send zero messages: what is the difference in how far, and how long, the information travels?**

A brake light is a signal on the car itself. It travels only one car back: the next car looks for the first car ahead, and the light hides everything behind that car. It also lasts only while the car is stopped: once the car moves again it is no longer red. The car right behind already perceives most of this through rule 2, so the signal adds little (0.84 → 0.77).

A mark is written on the road and stays there after the car has left. Any car can read it, up to `talk-range` (15) cells ahead, and with `evaporation` 0.2 it stays readable for about 5 ticks. The information travels further, to every car within 15 cells and not only the next one, and it lasts longer, because it outlives the stop. A jam moves backwards, so a car approaching a mark often finds the queue just there, and it has already started slowing down. That halves the hard brakes (0.84 → 0.36). The evaporation sweep shows that how long the information lasts is the key parameter: too short (0.8) and it is never read; too long (0.05) and it describes a road that no longer exists.

**3. The mean speed is about 2.0 in every row without a light. Why does talking make driving smoother but not faster?**

Communication can only lower a car's speed: `listen` sets `advice` to at most `max-speed` and can only lower it, and safety still comes from rule 2. Talking therefore changes *how* a car slows down (gradually, from further away, instead of dropping from 5 to 0 in one tick), not *how fast* the road flows. The mean speed is set by the density (25 cars on 100 cells) and by the random braking of rule 3, which keeps creating phantom jams; no message removes either. A car warned early still has to join the queue; it just reaches the queue's speed gently. When the advice is wrong or out of date, it even costs speed: marks with `evaporation` 0.05 drop the mean speed to 1.68.

**4. Unicast against broadcast: benefit, cost, robustness to p-loss. Why do lost messages never cause a crash in this model?**

**Benefit.** Broadcast avoids more hard brakes than unicast: 0.43 against 0.57 per tick (baseline 0.84). Unicast news travels backwards one car per tick, each car telling only the car behind it, so it may arrive too late for the cars further back. A broadcast reaches every car within 15 cells in a single tick.

**Cost.** Broadcast sends 23.4 messages per tick against 6.4, almost four times more. Many of them are useless: the cars ahead of the stopped car receive the message too, and discard it in `handle` because the jam is behind them.

**Robustness.** Both degrade smoothly as `p-loss` grows, and both are back to the baseline at `p-loss` 1. At `p-loss` 0.5, unicast keeps about half its benefit (0.84 → 0.72, against 0.84 → 0.59 without loss), and broadcast keeps about two-thirds of it (0.84 → 0.54, against 0.84 → 0.40). Broadcast is more robust because it is redundant: in a jam several cars stop and each one broadcasts, so a car usually hears the same news from more than one sender. Unicast is a chain: one lost message breaks the news for every car behind it.

**No crash.** A message can only lower `advice`, the speed a car allows itself; it never raises it. Safety comes from perception, not communication: rule 2 (`if speed > free [ set speed free ]`) is applied after `listen` at every tick, and it always caps the speed to the free cells ahead. A lost message means the car simply did not get the advice, so it behaves exactly as in lab 1, which never crashes. A lost message costs a hard brake, never a collision.

**5. Why do the messages per tick of broadcast grow when p-loss grows?**

A car broadcasts when it has just stopped (`speed = 0 and last-speed > 0`). The messages are the cars' warnings to slow down before the jam. When they are lost, more cars arrive at full speed and stop abruptly, so more cars "just stopped" and each sends a new broadcast to every car within range. Losing messages creates more stops, and each stop creates a burst of messages: 25.1 → 26.9 → 30.4 messages per tick for `p-loss` 0 → 0.5 → 1. `sent` is counted before the loss in `send`, so lost messages still count as sent: the price of talking is paid even when nobody hears.

Unicast does the opposite (6.4 → 6.0 → 5.7). A unicast message is sent every time a car slows down (`speed < last-speed`). With good advice, a car slows down in many small steps of 1, each one a message. Without advice, it slows down in fewer, larger drops, so it sends fewer messages.

**6. Write the conversation you traced in section 5.1, tick by tick. What would happen if the agree were lost?**

Trace (`set traffic-light? true set talk "request" setup repeat 60 [ go ]`, `p-loss` 0):

```
tick 13: (car 11) -> (light 25)  request [green]
tick 14: (light 25) -> (car 11)  agree [green]
tick 37: (light 25) -> (car 11)  inform [done]
```

- **Tick 13.** The ambulance (car 11) is idle and the light is now within 15 cells ahead of it. In `tell`, after moving, it sends `request (green)` to the light and switches to the state `waiting`.
- **Tick 14.** At the start of the tick, the light reads its mailbox in `act-light`. It is not holding green for anybody, so it answers `agree`, sets `hold?` to true, remembers the ambulance as `requester`, and turns green. The ambulance reads the `agree` at tick 15 and switches to `agreed`. The message was told at *t* and heard at *t* + 1.
- **Ticks 15 to 36.** The light holds green. At tick 30 it would normally have switched to red (`light-period` 30), but `act-light` skips the timer while `hold?` is true. The ambulance needs about 23 ticks for at most 15 cells because it is stuck behind cars that queued during the previous red phase. The light can hold green, but it cannot clear the queue in front of the ambulance.
- **Tick 37.** The ambulance has passed the light: seen from the ambulance, the light is now almost a whole lap ahead (more than `talk-range`). The light sends `inform (done)`, releases `hold?` and goes back to its cycle. The ambulance reads it at tick 38 and becomes `idle`. It had already gone back to `idle` by itself in `ask-for-green` once past the light, so the conversation is ready to start again on the next lap.

This follows FIPA-Request: `request` → `agree` → (the action: holding green) → `inform` done. A `refuse` would have been sent instead of `agree` if the light had already been holding green for another ambulance.

**If the `agree` were lost:** the light has already committed, because it received the request. It still holds green and still sends `inform done` once the ambulance has passed, so the ambulance still gets its green light. What breaks is the ambulance's knowledge of the conversation: it stays in `waiting` and never learns that the light agreed. In this model that does no harm, because `waiting` and `agreed` drive the same way and the state goes back to `idle` once past the light. In a real system the initiator could not tell "agreed, but the answer was lost" apart from "my request was lost".

**If the `request` were lost** (more serious): the light never hears it and keeps its normal cycle. The ambulance stays in `waiting`, and since it only sends a request when it is `idle`, it never asks again on this lap. It gets no priority until the next lap. The fix is a deadline: if no answer arrives within a few ticks of asking, ask again (exercise 2 of section 7). **If the `inform done` were lost:** no harm, because the light has already released the hold on its own, and the ambulance goes back to `idle` when it passes the light.

**7. `send` drops a list in a mailbox; `ask f [ set speed 0 ]` would be shorter. Why does a multi-agent system not do that?**

`ask f [ set speed 0 ]` is not communication. It runs the sender's code inside the receiver and changes its state directly, which is mind control. In a multi-agent system agents are autonomous: each one controls its own state and decides what a message means for it. With `send`, the receiver reads the message one tick later, interprets it in `handle`, and can ignore it, combine it with other messages, or keep only the most restrictive advice (`min list advice ...`). It also keeps perception (rule 2) as the final authority on safety.

`send` also models what real communication is like: it takes time (heard at *t* + 1), can be lost (`p-loss`), and can be counted (`sent`), so we can measure its cost. A direct `ask` is instantaneous, never fails and is free, which no real network is, and it would be impossible between real cars or between a car and a traffic light, which do not run each other's code. Encapsulation also keeps the model modular: the sender does not need to know how the receiver works, only the agreed message format (performative, sender, content).
