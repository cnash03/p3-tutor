# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  s1 is graded (`grades/0001-s1.json`): 2 correct, 2 partial, 2 wrong. s2 is not graded yet.
- s1 shows: knows the loop's shape, step limits as a safeguard, and that tool descriptions guide tool choice.
  Recurring mistake M4 (q2, q4): thinks the model runs tools itself; in truth the program runs them and each step is a separate model call.
  M3 (q6): thinks the model remembers earlier sessions on its own.
  Re-ask both with new numbers or wording until right; practice question given: who runs lookup_price?
  q5 was partial: knows the result goes back to the model, but not why.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
