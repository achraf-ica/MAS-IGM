## Observations
### Wolf Sheep Predation

In Wolf Sheep Predation, without grass and with the default settings, both species disappeared by tick 214 in the run with seed 1. More precisely the sheep disappeared at the 146th tick and then the rest of the wolves at 214.

### Wolf Sheep Predation with grass
With grass, both species survived for 1,000 ticks in three runs using seeds 1, 2 and 3. The settings were 150 sheep and 80 wolves, food gains of 4 for sheep and 20 for wolves, reproduction rates of 4% and 5%, and a grass regrowth time of 30 ticks. This worked in all three runs, but it does not guarantee survival every time.

### Both Species Dissapearing
Both species disappeared by tick 185 with seed 1 when we used 100 sheep and 250 wolves, food gains of 4 and 100, reproduction rates of 1% and 10%, and a grass regrowth time of 100 ticks.


### Flocking

I tested each rule of the Flocking model on its own by setting the other two `-turn` sliders to 0. With only `max-align-turn` above 0, the birds merged into a single group and flew in the same direction, even though every bird started at a random position and heading. With only `max-cohere-turn` above 0, the movement stayed random and chaotic: birds were pulled toward their neighbours, but no common heading appeared, so no stable flock formed. With only `max-separate-turn` above 0, the movement was also random, since the birds simply avoided each other without organising into anything. Alignment is therefore the one rule that is enough, by itself, to make birds fly in the same direction. However, alignment alone does not make a complete flock: cohesion is what keeps the group together, and separation is what stops the birds from overlapping, so the default flocks need all three rules. The flock is an emergent result of purely local rules, since each bird only reacts to the neighbours within its `vision` and no bird is told where the group should go.



### Segregation
| `%-similar-wanted` | % similar at the end | ticks needed | num-unhappy at the end |
| --- | --- | --- | --- |
| 30 | 74.88 | 20 | 0 |
| 50 | 85.35 | 31 | 0 |
| 75 | 95.74 | 200 (not settled) | 185 |
| 80 | 50.07 | 200 (not settled) | 2,358 |

Settings: density 95%, seed 1.

Above about 75%, the city no longer settles: households keep moving, and at 80% the similarity even collapses to about 50%.


## Questions

1. **What is emergent in your traffic model? Name one property of the whole road that no rule of a single car mentions.**
The phantom jam: a cluster of slow or stopped cars that moves backwards along the road while every car in it moves forwards. No car's rule mentions a jam or a direction for it. Each car only accelerates, avoids the car ahead and sometimes brakes at random. The mean speed of the road and its flow (number-of-cars / 100 × mean speed) are also properties of the whole road that no single car's rule contains.

2. **Which of the four rules causes the phantom jams? Give the experiment that shows it.**
Rule 3, random braking, triggers slowdowns, while rule 2, slowing down to avoid the car ahead, propagates them to following cars. To test this, I used BehaviorSpace with the traffic light switched off, ran the model for 500 ticks, and calculated the mean speed over five runs. At 25 cars, the mean speed decreased from 3.0 cells per tick at `p-brake` = 0 to 1.84 at `p-brake` = 0.2. At 40 cars, it decreased from 1.5 to 1.0 cells per tick. When `p-brake` = 0, the five runs were identical, showing that random braking was no longer triggering slowdowns. However, congestion alone could still reduce the mean speed, even without random braking.



3. **What changes with p-brake = 0? Answer for 10 cars and for 40 cars.**
With 10 cars, all five runs end at exactly 5.0: every car reaches `max-speed` after the start-up and none stays stopped. With 40 cars, all five runs end at exactly 1.5 cells per tick, which is (100 − 40) / 40. The cars are slow because there is little free road, not because of random braking, and every run gives the same result.

**4. What does the traffic light cost in mean speed, at 10, 25 and 50 cars? When does it cost almost nothing, and why?**

Settings: `p-brake` = 0.2, `max-speed` = 5, `light-period` = 30, 500 ticks, mean of 5 runs.

| Cars | Mean speed without light | Mean speed with light | Cost |
|---:|---:|---:|---:|
| 10 | 4.700 | 0.000 | 4.700 |
| 25 | 2.240 | 0.456 | 1.784 |
| 50 | 0.700 | 0.412 | 0.288 |

The traffic light costs the least at 50 cars, reducing mean speed by only 0.288 cells per tick. At this density, traffic is already moving slowly because of congestion, so the additional reduction in mean speed caused by the light is relatively small. At 10 cars, however, all five runs with the light on end with a mean speed of zero, which is worth checking against the model's behavior.



**5. Why do you need repetitions, and how many did you need (section 5.3)?**

Repetitions are necessary because random braking and the initial positions of the cars can produce different results in each run. A single run may therefore be misleading. Repeating the experiment allows us to calculate the mean speed and estimate the variability between runs.

Using the five runs with `p-brake` = 0.2 and the traffic light switched off, the estimated number of repetitions needed to obtain a standard error below 0.05 is:

| Cars | Mean speed | Standard deviation (s) | Estimated repetitions needed |
|---:|---:|---:|---:|
| 10 | 4.700 | 0.224 | 21 |
| 25 | 2.240 | 0.157 | 10 |
| 50 | 0.700 | 0.058 | 2 |

The required number of repetitions differs because the variability between runs depends on traffic density. At 10 and 25 cars, the observed variation is greater, so more repetitions are needed to estimate the mean speed precisely. At 50 cars, the observed variation is smaller, so fewer repetitions are needed.

These numbers are estimates based on the standard deviations observed in the initial five runs. They do not guarantee that future runs will have the same variability. When `p-brake` = 0, the runs described in the separate experiment were identical, because random braking no longer introduced variation.



