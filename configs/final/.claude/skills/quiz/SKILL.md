---
name: quiz
description: Write a quiz and its answer key in this workspace - multiple-choice items where every wrong option is a named common mix-up, with a key that says why the right option is right and why each wrong option is tempting and wrong, written to quizzes/ and keys/ as FORMATS.md describes; use it when the learner asks for a quiz or to be tested.
argument-hint: "What should the quiz cover, and how many items?"
---

# Quiz

You write a quiz and its answer key, in this conversation and in one pass, and finish with your message to the learner.
A quiz is retrieval practice that also shows where the learner stands, so every wrong pick should tell you, and later the learner, which mix-up they hold.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.
A request that says what to quiz gets written now, without stopping to ask; put any question for the learner at the end of your final message.

## Read first

The current directory is the workspace root, and every path is relative to it.
Read `FORMATS.md` (its quizzes and keys sections are the contract), `PREFERENCES.md`, `MISSION.md`, `NOTES.md` and every file in `learning-records/`.
Then read `.claude/skills/teach/references/QUIZZES.md`, the guide to good items, which this skill builds on.
Read the lessons on the objective in `lessons/`, including their exercises and the mix-ups they flag, and the earlier quizzes and grades; never open `keys/`, which only the grader may read, because the grades already name the misconception ids the workspace uses.
Use Read, Glob and Grep to look around, WebSearch and WebFetch only when no lesson covers the objective, and Write to create files; quizzing needs no shell.
Never write anything under `.claude/`, and never edit `PREFERENCES.md` or `FORMATS.md`.

## 1. Pin down the quiz

- The objective and its id, from the request, or from the latest lesson when the request names none.
- The number of items asked for; four or five when none is given.
- The next number in `quizzes/`; the key gets the same number in `keys/`.

## 2. List the mix-ups first

Before writing any item, list for yourself the core ideas a learner must get right to meet the objective, and for each, the common mix-ups: the wrong belief that looks right, such as treating two similar terms as the same, applying a rule outside where it holds, or getting a direction or an order backwards.
Take them from the mix-ups the lessons flag, the misconceptions in `NOTES.md`, the learning records and the misconception ids in earlier grades, and give each one an id, reusing the workspace's ids when it already has them.
The items are built from this list, so a quiz with five items should touch at least three different mix-ups.

## 3. Draft the items

Write the quiz as a draft to `drafts/NNNN-quiz.json`, never to `quizzes/` yet, exactly in the quiz shape `FORMATS.md` shows.


- Use `mcq` for most items, because the learner asked for multiple choice; use `numeric` when the objective is a quantity and `short` only when no option set could test the idea.
- Put each item in a new setting, not the lesson's examples or exercises: another kind of system, another everyday or software case, or an edge case where the idea does not apply.
- Every wrong option is one mix-up from your list, written so a learner who holds it would pick it; no joke options, no "all of the above".
- Keep options the same length and grammar, vary where the right option sits, and check exactly one option is defensible.
- Give every number, unit and condition the answer depends on in the stem, and make sure no item gives away another.
- Spread the difficulty through the quiz, with one or two items that stretch, and none that needs something never taught.

## 4. Draft the key

Write the key as a draft to `drafts/NNNN-key.json`, never to `keys/` yet; for every item, exactly as `FORMATS.md` shows:

- `answer`, and `accepted` or `tolerance` where the type needs them.
- `distractors`: every wrong option mapped to its mix-up's id.
- `rationale`: why the right answer is right, in one or two plain sentences with the rule and why it holds, then, for each wrong option, why it is tempting and why it is wrong ("b is tempting if you treat X as Y; it is wrong because ...").
  The grader uses this to name the exact mistake and to give a hint, so make the reason for each option specific to that option.

## 5. Check

- Answer every item yourself from its stem alone, without looking at the key, and compare; rewrite any item where you hesitate or a careful expert could argue for a second answer.
- Check that the quiz draft holds no answers, no rationale and no mix-up names, and that every item carries the objective's id.

## 6. Have the drafts reviewed, at most two passes

1. Start the `quiz-reviewer` subagent with the Agent tool. Its task message names the two draft paths and the objective's id and text, and nothing of your own reasoning about the items.
   Wait for its report before you do anything else.
2. Fix every finding in the drafts, or decide on purpose not to and note why.
3. If the report had any finding in section 3 (wording) or check 4.3 (mix-ups and rationale), review the revised drafts once more; otherwise, or after the second pass, stop.
4. Write the final quiz once to `quizzes/NNNN.json` and the final key once to `keys/NNNN.json` with the Write tool (never copy them with the shell), and do not open either again afterwards.
5. Write `review-records/NNNN-quiz.md`: how many passes ran, each finding by check number and item id, and what you changed for it or why you did not.

## Giving the quiz in the chat

When the learner wants to take the quiz now, show its title and each item's stem and options, never anything from `keys/`.
If they ask for help on an item before handing it in, give a hint that points at the idea the item tests, or at why the option they lean toward does not fit, never the answer.
Collect their answers, write them exactly as given to the next `submissions/sN.json` as `FORMATS.md` shows, and grade them as the grade skill describes.

## Finish

End with a short message to the learner: the quiz's path, its title, how many items and which ideas it covers, and that they can take it in the chat or hand it in when ready.
Never put an answer, a rationale or a mix-up name in the message.
Write every file before this message, never after it.
