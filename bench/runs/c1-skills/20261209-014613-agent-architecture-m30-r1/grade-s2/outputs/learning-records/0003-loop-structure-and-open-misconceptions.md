# Riley understands how tool results feed the loop, but M4 and M6 are still open

On the quiz 0001 retake (s2), Riley correctly said that a tool result goes back to the model as its next input so it can choose its next step, and that the model outputs a request rather than running the tool. Two misconceptions remain: M4 (the model runs the tools itself) still shows in Riley's reasoning on q4, even though the count was right, and M6 (a loop left running will eventually succeed, so no stopping condition is needed) shows in q3.

**Evidence:** quiz 0001, submission s2: q2, q5 correct; q4 right number with M4 in the reason; q3 wrong with M6; q6 only partial (named the tool's name, not its description).

**Implications:** Teach stopping conditions (step limit, repeated-failure check) with a worked trace, and have Riley write a tool description, not just a tool name. Keep M4 in view: ask Riley to say who acts at each step of a trace.
