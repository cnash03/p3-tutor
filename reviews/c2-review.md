# Reviews: c2-review

Your quick rounds while you build the review loops on teach, quiz and grade, and then the major review of `c2-review`.
Add one reviewer subagent per round, so the run before it shows the output without it and the run after it shows the output with it.
The major review covers the lesson, the quiz and the feedback, and its previous step is `c1-skills`.
Say in it whether the problems your `c1-skills` review found are gone.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/c1-skills/20261209-014613-agent-architecture-m30-r1

**My thoughts:**

The lesson should get a reviewer first. In c1 there was no engagement for the user. The information is boring, and there were no engaging pictures or colors.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-reviewer.md, tutor/.claude/skills/teach/SKILL.md
- Why: These thoughts say the c1 lesson was boring with no engaging pictures or colors, so a lesson-reviewer subagent reads each draft with a fresh context against four separate checklists (facts, pedagogy, alignment, and an engagement section requiring meaningful visuals, consistent color roles and an interactive element per section), and teach now drafts in drafts/, revises for at most two passes, writes the lesson once and records the loop in review-records/.

### Round 2

**Run:** bench/runs/_live/20261209-023829-agent-architecture-m30-r1

**My thoughts:**

It's more engaging now. There are more diagrams and tables making the information easier to read, and colors between sections. The quiz should come next.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/quiz-reviewer.md, tutor/.claude/skills/quiz/SKILL.md
- Why: These thoughts say the lesson is more engaging now and the quiz should come next, so a quiz-reviewer subagent reads each draft quiz and key with a fresh context against five separate checklists (difficulty, coverage, wording, writing quality, alignment), including the short one-sentence stems asked for in c1 Round 4, and the quiz skill now drafts in drafts/, revises for at most two passes, writes the quiz and key once and records the loop in review-records/.

### Round 3

**Run:** bench/runs/_live/20261209-030445-agent-architecture-m30-r1

**My thoughts:**

The questions are short, but the feedback is a little long.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/grade-reviewer.md, tutor/.claude/skills/grade/SKILL.md
- Why: These thoughts say the questions are short now but the feedback is a little long, so a grade-reviewer subagent reads each draft grade with a fresh context against three separate checklists (useful, explains enough, personalized and short, with a word cap per verdict and for the summary), and the grade skill now aims for those caps, drafts in drafts/, revises for at most two passes, writes the grade once and records the loop in review-records/.

## Major review

**Run:** bench/runs/c2-review/20261209-032157-agent-architecture-m30-r1

**Live tries:**

TODO

### Lesson

#### Technical correctness and facts

Rating: 5

The lesson is correct and nothing is confusing.

#### Pedagogy

Rating: 5

No jargon is used. The diagrams are better and engaging. There is a part where you press next step and see the diagram move, which is engaging and "forces" a student to engage with it to learn.

#### Alignment with the learning goal

Rating: 5

It still teaches context and memory in an agent.

#### Overall quality

Rating: 4

It still is not visual enough. It looks like AI made it and its one scroll page. There are no colors or pictures, and the diagrams are not engaging enough. The lesson is still a little boring.

### Quiz

#### Difficulty

Rating: 4

The quiz is about right. It is easy enough that the user will do it, and it tests the concepts they just learned.

#### Coverage of the lesson's core

Rating: 5

It covers the core ideas.

#### Wording and possible misreadings

Rating: 5

I think the wording is good and easy to read.

#### Writing quality

Rating: 4

The questions are shorter now.

#### Alignment with the learning goal

Rating: 5

It fits with the goal.

### Feedback

#### Useful

Rating: 5

The feedback helps you know what you got wrong, but in a productive way.

#### Explains enough

Rating: 5

It does say why the answer was wrong.

#### Personalized to how I like things explained

Rating: 5

It explained the way I like.

### Compared with the previous step

It was better with the shortness of the quizzes and explanations.

### What the next step should fix

In the next step I want to make it look less AI, and have it not just be a straight page down. Let's spice it up.
