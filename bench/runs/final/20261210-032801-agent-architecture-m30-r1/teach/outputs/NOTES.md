# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has not met workflows versus agents, or multi-agent systems (sub-agents are only mentioned in passing in lesson 0001).
- Has no machine-learning background beyond one statistics course.
- Context and memory (O3) were taught in lesson 0001 but not yet checked; quiz 0002 is ready.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- Lesson 0001 (O3, 30 min) teaches: the context window and token cost with hand-computed numbers, growth between steps (clearing, compaction), memory as saved notes between sessions, and retrieval (up front vs just in time), ending in a four-bucket sorting checklist. Quiz 0002 is mcq-only, as PREFERENCES.md asks.
- Lesson numbers are invented illustrations (assumed token sizes); when Riley builds the assistant, they should measure real token counts.
- If Riley misses quiz items, re-ask with new numbers or wording, per PREFERENCES.md. The lesson-0001 worked numbers: 1,130 / 1,470 / 4,010 / 4,150 per call.
- Next: workflows versus agents, then multi-agent splits (where sub-agents' clean contexts pay off).
