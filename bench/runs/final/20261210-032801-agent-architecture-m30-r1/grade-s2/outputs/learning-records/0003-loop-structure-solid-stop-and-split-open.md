# Riley knows the loop and who requests tools; stopping conditions and the program/model split are still shaky

On the spaced-practice attempt (quiz 0001, s2), Riley correctly identified the loop as what makes an agent, that the model outputs a tool request, and why results go back to the model. Still open: M6 (assuming a looping agent will eventually succeed, so no step limit is needed), and M4 (saying the model "runs" tools itself, though the call count was right).

**Evidence:** quiz 0001, submission s2, items q1, q2, q5 correct; q3 wrong (M6); q4 partial (M4); q6 partial (relied on the tool's name only, not its description).

**Implications:** Next lessons should show stopping conditions and who runs what, and that the model reads a tool's description, not just its name, before moving on to context and memory.
