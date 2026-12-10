# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering, Sept 2025)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context rot, attention budget, up-front vs just-in-time retrieval, compaction, note-taking, sub-agents. Use for: what to keep in context and how to shrink it.
- [Docs: Context windows (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, how turns accumulate, compaction and context editing. Use for: exact definitions and what is resent each call.
- [Article: "Managing context on the Claude Developer Platform" (Anthropic)](https://claude.com/blog/context-management)
  The memory tool (client-side file storage) and context editing. Use for: how memory between sessions is built. Its performance numbers come from an unexplained internal evaluation.

## Wisdom (Communities)

- Local: the senior design team and its design reviews.
  Use for: arguing each piece of information into a bucket (every call, retrieved, saved, dropped).

## Gaps

- A high-trust, moderated community for agent builders has not been chosen yet.
