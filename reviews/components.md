# Components

One entry for every skill and every subagent you built, from `c1-skills` to `final`, including the ones you dropped, even one you took out again before any snapshot.
The heading is the skill's folder name or the subagent's `name` from its frontmatter, and `reviews/README.md` says what each field holds.
Replace the empty entry at the bottom with your first component, and copy it for each one after that.
Claude Code may fill in Kind, Step added, and With and without; Purpose, Review and Kept in final are yours.

<!--
An example of a finished entry:

### quiz-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: My c1 review found two quiz items that could be read two ways (q2 and q4) and one whose correct option repeated the stem; a reviewer with a fresh context reads the draft the way a learner will, which the quiz skill writing its own items cannot do, so it is a subagent and not a step in the skill.
- With and without: reviews/c2-review.md, Round 1 (without) and Round 2 (with)
- Review: Without it, q2 asked which design "is better" with no criterion; with it, every stem names its criterion and the reviewer's record shows two items flagged and fixed in one pass, for about 0.6M more tokens per quiz, which I think a quiz is worth, because a misread item teaches the wrong thing.
- Kept in final: yes
-->

### grade

- Kind: skill
- Step added: c1-skills
- Purpose: How you gain the knowledge in the first place, before you get graded on it.
- With and without: reviews/c1-skills.md, Round 1 (without) and Round 2 (with)
- Review: TODO
- Kept in final: yes

### teach

- Kind: skill
- Step added: c1-skills
- Purpose: Feedback, so you understand it when you got something wrong.
- With and without: reviews/c1-skills.md, Round 2 (without) and Round 3 (with)
- Review: TODO
- Kept in final: yes

### quiz

- Kind: skill
- Step added: c1-skills
- Purpose: Repetition for the user, to make sure they got it right.
- With and without: reviews/c1-skills.md, Round 3 (without) and Round 4 (with)
- Review: TODO
- Kept in final: yes

### tutor

- Kind: skill
- Step added: c1-skills
- Purpose: More help when the user is confused about what was taught.
- With and without: reviews/c1-skills.md, Round 4 (without) and the c1-skills full run, bench/runs/c1-skills/20261209-014613-agent-architecture-m30-r1 (with)
- Review: TODO
- Kept in final: yes

### lesson-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: To review the lesson content and provide feedback on its clarity and effectiveness.
- With and without: reviews/c2-review.md, Round 1 (without) and Round 2 (with)
- Review: TODO
- Kept in final: no

### quiz-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: To review the quiz content and provide feedback on its quality and effectiveness.
- With and without: reviews/c2-review.md, Round 2 (without) and Round 3 (with)
- Review: TODO
- Kept in final: yes

### grade-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: This reads the draft grade with a fresh context against three separate checklists (useful, explains enough, personalized and short, with a word cap per verdict and for the summary), and the grade skill now aims for those caps, drafts in drafts/, revises for at most two passes, writes the grade once and records the loop in review-records/.
- With and without: reviews/c2-review.md, Round 3 (without) and the c2-review full run, bench/runs/c2-review/20261209-032157-agent-architecture-m30-r1 (with)
- Review: TODO
- Kept in final: no , because it reads the draft grade and that is not the most important thing im worried about. the key is the quiz and the engagement to me.

### lesson-designer

- Kind: subagent
- Step added: c3-split
- Purpose: This fixed the borning layout of the lesson, which was one straight page down with no engagement for the user, and made it look less AI-made with a more interactive design.
- With and without: reviews/c3-split.md, Round 1 (without) and Round 2 (with)
- Review: TODO
- Kept in final: yes

### grader

- Kind: subagent
- Step added: final
- Purpose: TODO
- With and without: no quick round of its own; it came in with the guard in final, so c3-split's grade-s1 and grade-s2 (without) against final's (with)
- Review: TODO
- Kept in final: yes
