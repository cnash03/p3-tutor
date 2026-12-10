# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite resource, context rot, just-in-time retrieval, compaction, note-taking, sub-agents. Use for: what to keep in context, and when to split work across agents.
- [Docs: Context windows (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, how each turn re-sends history, clearing and compaction. Use for: exact definitions and token accounting.
- [Docs: Memory tool (Claude Platform)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Client-side file memory in a /memories directory, its commands, and path safety. Use for: how notes persist between sessions.
- [Article: "Introducing Contextual Retrieval" (Anthropic Engineering)](https://www.anthropic.com/engineering/contextual-retrieval)
  Chunking, embeddings plus keyword search, and measured retrieval failure rates. Use for: finding the right page in a long manual.

## Wisdom (Communities)

No community verified yet. Ask course staff and makerspace users to test the assistant on real questions.
