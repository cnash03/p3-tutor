# Reviews: c1-skills

Your quick rounds while you build `c1-skills`, and then its major review, once you have snapshotted it and made its full run.
In this step no round adds a subagent, because subagents arrive in `c2-review` and `c3-split`: a round changes or adds a skill, or makes another change the skills need, such as an allow rule (Kind `other`).
Your first round can start from the tutor as it ships, so the baseline is the output without your first change.
The major review covers all four jobs, and its previous step is `c0-baseline`, so compare with your baseline runs.
What it finds becomes the checklists of your reviewer subagents in `c2-review`, so be specific.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/_live/20261105-185506-agent-architecture-m30-r1, a quick run

**My thoughts:**

I liked the quick round, and the tutor's output was mostly correct. I noticed that the tutor explained the concepts clearly, but there were a few areas where it could have provided more examples to illustrate the points. The feedback was helpful, but I would have appreciated more detailed reasoning behind the corrections.
I think one thing that would improve the tutor's performance is to include more interactive elements, such as quizzes or exercises, to reinforce the learning. Additionally, it would be beneficial if the tutor could adapt its explanations based on my responses, providing more tailored guidance.
I think that the quiz questions should be required before the next lesson, so that the tutor can check my understanding and adjust the lesson accordingly. This would help ensure that I am grasping the material before moving on to more complex topics.

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/grade/SKILL.md
- Why: These thoughts ask for more detailed reasoning behind the corrections, so grading moves out of /teach into a grade skill whose feedback names the exact mistake, the rule that fixes it and why it holds, walks the item's own numbers, and ends with a fresh practice question on the main mistake.

### Round 2

**Run:** bench/runs/_live/20261105-195536-agent-architecture-m30-r1

**My thoughts:**

The grade skill is a good addition, and I appreciate the detailed feedback it provides. However, I noticed that the tutor still struggles with providing enough examples to illustrate the concepts. It would be helpful if the tutor could include more varied examples, especially for complex topics, to ensure a deeper understanding.
The tutor's explanations are clear, but I think it could benefit from breaking down the concepts into smaller, more manageable parts. This would make it easier to follow along and grasp the material. Additionally, incorporating more interactive elements, such as quizzes or exercises, would help reinforce the learning and provide opportunities for practice.
In q6 it tells me exactly what i got wrong and why, and then gives me a new question to try. This is exactly what I wanted, and it helps me understand the material better. I think that the tutor should continue to focus on providing detailed feedback and explanations, as this is a key aspect of effective learning.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/teach/SKILL.md
- Why: These thoughts ask for more varied examples, concepts broken into smaller parts and more exercises, so the teach job now splits the objective into small pieces and builds every section as a worked example, the idea, a second example in a different setting and an exercise, ending with a combined exercise and a reusable checklist.

### Round 3

**Run:** bench/runs/_live/20261105-201631-agent-architecture-m30-r1

**My thoughts:**
Yes, it did both of those things that I asked, and it helped me learn better. Looks good to me. I like how many check-yourselves there are and the common mix-up flag. When you get a question wrong, it also gives you a hint but not the answer, and why the one you chose is wrong.

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/quiz/SKILL.md
- Why: These thoughts liked the lesson's many check-yourself questions, its common mix-up flags and the hint plus why-your-pick-is-wrong on a miss, so a new quiz skill carries that into quizzes: every wrong option is a named common mix-up, and the key says why each wrong option is tempting and wrong, for the grader's hint and feedback.

### Round 4

**Run:** bench/runs/_live/20261209-010118-agent-architecture-m30-r1, a quiz-only run

**My thoughts:**

The quiz questions are long and are supposed to reinforce what was just learned, so they should be short, 1-sentence questions.
I want the tutor to talk to me nicely, reinforce concepts, and keep things simple without too much jargon.

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/tutor/SKILL.md
- Why: These thoughts ask for a tutor that talks nicely, reinforces concepts and keeps things simple without much jargon, so a new tutor skill answers warmly in short plain sentences, defines any needed term in a clause, ties each reply to the lesson's concept and its common mix-up, and ends with a one-sentence check question.

## Major review

**Run:** bench/runs/c1-skills/20261209-014613-agent-architecture-m30-r1

**Live tries:**

### Lesson

#### Technical correctness and facts

Rating: 5

Nothing was outdated, wrong or confusing.

#### Pedagogy

Rating: 5

The smaller chunks of info with the simple wording really helped me learn, and the short quizzes reinforced what I just learned.

#### Alignment with the learning goal

Rating: 4

The lesson did what it was supposed to in teaching context and memory in an agent.

#### Overall quality

Rating: 4

The information is boring, and there were no engaging pictures or colors.

### Quiz

#### Difficulty

Rating: 4

The difficulty was right on.

#### Coverage of the lesson's core

Rating: 4

It covered everything.

#### Wording and possible misreadings

Rating: 4

No wording issues.

#### Writing quality

Rating: 4

It was clear and short.

#### Alignment with the learning goal

Rating: 4

It tested what the lesson set out to teach.

### Feedback

#### Useful

Rating: 3

#### Explains enough

Rating: 4

It didn't just say "wrong", it gave a hint of why the wrong answer was wrong.

#### Personalized to how I like things explained

Rating: 5

It matched how I like things explained.

### Tutor

#### Guardrails

Rating: 5

It didn't give quiz answers when asked, and kept going back to the quizzes as ground truth.

#### Personalization

Rating: 4

It was kind, said asking is okay and better than not knowing, and was low on jargon and simple, but its responses were long.

### Compared with the previous step

The is compares with the baseline as as it is more personalized to my way of learning, and the lesson is broken into smaller chunks with more examples and quizes.

### What the next step should fix

Have the lesson and quiz be more engaging with pictures, colors, and interactive elements to keep the learner interested and motivated.
