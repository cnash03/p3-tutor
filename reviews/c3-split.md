# Reviews: c3-split

Your quick rounds while you split up the teach job, and then the major review of `c3-split`.
Add one subagent of the teach pipeline per round, so the run before it shows the lesson without it and the run after it shows the lesson with it.
The major review covers the lesson only, and its previous step is `c2-review`.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/c2-review/20261209-032157-agent-architecture-m30-r1

**My thoughts:**

The lesson should get a designer helper first. I want it to look less AI and not just be a straight page down. The designer should handle the layout and visuals, like tabs or clickable sections, side-by-side boxes, and more diagrams that move when you press next step, since that part forced me to engage.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-designer.md, tutor/.claude/skills/teach/SKILL.md
- Why: These thoughts ask for a designer helper so the lesson looks less AI-made and is not one straight page down, so the teach skill now writes only the content and a lesson-designer subagent builds the page from it: sections one at a time with next and previous buttons, step-through diagrams in every main section, side-by-side example boxes and click-to-check exercises, all inline and offline, before the lesson-reviewer loop runs as before.

### Round 2

**Run:** bench/runs/c3-split/20261210-025016-agent-architecture-m30-r1

**My thoughts:**

I like the new layout! I have one concern: When you press next section, you have to scroll back up to the top of the page. It should go to the top automatically.

**What changed:**

- Kind: other
- Files: tutor/.claude/agents/lesson-designer.md
- Why: These thoughts like the new layout but say that after pressing next section you have to scroll back up by hand, so the lesson-designer now has every section change scroll the page to the top of the new section and move focus to its heading.

## Major review

**Run:** bench/runs/c3-split/20261210-025016-agent-architecture-m30-r1

**Live tries:**

TODO

### Lesson

**Run:** bench/runs/c3-split/20261210-025016-agent-architecture-m30-r1

#### Technical correctness and facts

Rating: 5

The correctness is 100%.

#### Pedagogy

Rating: 5

The layout problem is fixed, and it jumps to the top now.

#### Alignment with the learning goal

Rating: 5

It still teaches about context and memory in an agent.

#### Overall quality

Rating: 5

### Compared with the previous step

TODO

### What the next step should fix

The cost is not worth it. The lesson used 3.09M tokens against 1.67M in c2, almost 2x, which is a lot of tokens for some UI changes.
If we could have the same layout and scrolling in c2, that would be better. The next step should fix the layout and scrolling without splitting the teach job, so it costs less.