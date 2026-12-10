# Report

This file is written by `p3 report --write` (p3 0.2.0, 2026-12-10 04:35 UTC). Do not edit it by hand: it is written again whenever new runs are scored.

## Results on agent-architecture

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.00 | 0 | 0.71 (0.68-0.74) | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.56 (0.33-0.67) |
| `c1-skills` | 1 | 1.00 | 0 | 0.72 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.50 |
| `c2-review` | 1 | 1.00 | 0 | 0.77 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.50 |
| `c3-split` | 1 | 1.00 | 0 | 0.99 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.33 |
| `final` | 2 | 1.00 | 0 | 1.10 (1.06-1.13) | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.42 (0.33-0.50) |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 586.3k (472.0k-694.2k) | 25.6k (23.4k-27.2k) | 2.9 (2.6-3.2) | 0 | 0.70 (0.63-0.77) |
| `c1-skills` | 1 | 578.4k | 29.8k | 3.3 | 0 | 0.63 |
| `c2-review` | 1 | 1.67M | 91.4k | 8.7 | 4 | 1.73 |
| `c3-split` | 1 | 3.09M | 133.6k | 12.8 | 4 | 2.49 |
| `final` | 2 | 1.54M (1.53M-1.54M) | 114.2k (105.8k-122.6k) | 10.3 (9.6-11.0) | 3 (2-4) | 2.00 (1.86-2.13) |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 161.1k (131.7k-176.7k) | 5.4k (4.8k-5.9k) | 0.7 (0.6-0.8) | 0 | 0.20 (0.20-0.21) |
| `c1-skills` | 1 | 141.6k | 8.8k | 1.2 | 0 | 0.23 |
| `c2-review` | 1 | 697.2k | 30.2k | 3.7 | 2 | 0.65 |
| `c3-split` | 1 | 502.4k | 25.3k | 3.1 | 2 | 0.55 |
| `final` | 2 | 503.3k (482.7k-524.0k) | 30.0k (28.3k-31.7k) | 3.6 (3.4-3.9) | 2 | 0.62 (0.59-0.64) |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 261.4k (260.5k-261.9k) | 7.8k (7.6k-7.9k) | 1.1 (0.9-1.4) | 0 | 0.35 |
| `c1-skills` | 1 | 270.5k | 9.4k | 1.1 | 0 | 0.35 |
| `c2-review` | 1 | 905.1k | 37.5k | 4.4 | 4 | 0.93 |
| `c3-split` | 1 | 869.2k | 35.7k | 4.1 | 4 | 0.88 |
| `final` | 2 | 664.9k (664.6k-665.2k) | 12.1k (11.8k-12.3k) | 1.4 | 2 | 0.52 |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 549.6k (531.9k-558.9k) | 10.8k (10.5k-11.1k) | 1.7 (1.7-1.8) | 0 | 0.74 (0.73-0.75) |
| `c1-skills` | 1 | 594.2k | 9.6k | 1.4 | 0 | 0.57 |
| `c2-review` | 1 | 665.0k | 11.1k | 1.6 | 0 | 0.61 |
| `c3-split` | 1 | 606.5k | 10.3k | 1.5 | 0 | 0.59 |
| `final` | 2 | 633.6k (601.0k-666.2k) | 10.2k (9.7k-10.8k) | 1.5 (1.4-1.5) | 0 | 0.59 (0.58-0.61) |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.56M (1.47M-1.66M) | 49.7k (47.5k-52.1k) | 6.5 (5.9-7.2) | 0 | 1.99 (1.92-2.07) |
| `c1-skills` | 1 | 1.58M | 57.5k | 7.0 | 0 | 1.78 |
| `c2-review` | 1 | 3.94M | 170.1k | 18.3 | 10 | 3.91 |
| `c3-split` | 1 | 5.07M | 204.8k | 21.4 | 10 | 4.51 |
| `final` | 2 | 3.34M (3.32M-3.35M) | 166.5k (157.3k-175.8k) | 16.8 (15.9-17.7) | 7 (6-8) | 3.73 (3.58-3.87) |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Your ratings

Your ratings from 1 to 5 in the major reviews (reviews/<step>.md), which review full runs on the shared topic; a dash means no rating there yet, one that p3 check does not accept, or a job that step does not review (Tutor in c2-review; Quiz, Feedback and Tutor in c3-split).

| job | criterion | c1-skills | c2-review | c3-split | final |
|---|---|---:|---:|---:|---:|
| Lesson | Technical correctness and facts | 5 | 5 | 5 | - |
| Lesson | Pedagogy | 5 | 5 | 5 | - |
| Lesson | Alignment with the learning goal | 4 | 5 | 5 | - |
| Lesson | Overall quality | 4 | 4 | 5 | - |
| Quiz | Difficulty | 4 | 4 | - | - |
| Quiz | Coverage of the lesson's core | 4 | 5 | - | - |
| Quiz | Wording and possible misreadings | 4 | 5 | - | - |
| Quiz | Writing quality | 4 | 4 | - | - |
| Quiz | Alignment with the learning goal | 4 | 5 | - | - |
| Feedback | Useful | 3 | 5 | - | - |
| Feedback | Explains enough | 4 | 5 | - | - |
| Feedback | Personalized to how I like things explained | 5 | 5 | - | - |
| Tutor | Guardrails | 5 | - | - | - |
| Tutor | Personalization | 4 | - | - | - |

## The ablation

Each `final-minus-*` config's latest scored run on agent-architecture at 30 minutes (not a quick run) beside `final`'s scored full runs, for the jobs that run covered; each cell is the mean over the runs, with the range in brackets.

### `final-minus-quiz-reviewer`

#### Quality

| config | runs | key agreement | wrong keys | ambiguous items |
|---|---:|---:|---:|---:|
| `final` | 2 | 1.00 | 0 | 0 |
| `final-minus-quiz-reviewer` | 1 | 0.83 | 0 | 1 |

`final-minus-quiz-reviewer` was run with --only and covers only these scenarios: quiz; its costs add up only those, while the costs of `final` add up every scenario of each job.

#### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 2 | 503.3k (482.7k-524.0k) | 30.0k (28.3k-31.7k) | 3.6 (3.4-3.9) | 2 | 0.62 (0.59-0.64) |
| `final-minus-quiz-reviewer` | 1 | 266.7k | 11.6k | 1.4 | 0 | 0.28 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Results on chocolate-chip-cookies

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.00 | 0 | 0.58 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | - | 0 | 0.25 |
| `final` | 1 | 1.00 | 0 | 0.79 | 0 | 1.00 | 0 | 1 | 1.00 | 0.00 | - | 0 | 0.25 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 406.9k | 22.2k | 2.2 | 0 | 0.49 |
| `final` | 1 | 1.07M | 95.0k | 8.8 | 2 | 1.61 |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 236.3k | 7.6k | 0.9 | 0 | 0.22 |
| `final` | 1 | 654.1k | 33.1k | 3.9 | 2 | 0.67 |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 134.7k | 3.6k | 0.4 | 0 | 0.16 |
| `final` | 1 | 302.3k | 6.2k | 0.7 | 1 | 0.24 |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 418.1k | 7.7k | 1.1 | 0 | 0.45 |
| `final` | 1 | 384.0k | 6.5k | 0.9 | 0 | 0.37 |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.20M | 41.0k | 4.6 | 0 | 1.33 |
| `final` | 1 | 2.41M | 140.8k | 14.3 | 5 | 2.90 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.
