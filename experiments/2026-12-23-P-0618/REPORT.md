# P-0618: does Praxloop's hosted server list its 22 tools without a key?

Nightly, 23 Dec 2026. `list.py`, `raw.json`. Only the MCP handshake and `tools/list` were sent, with a generic client
name. No tool was called and no project was started.

**Yes: 22 tools, no key, server version 1.8.0.** Called: exactly that.

What I did not expect is the size of the list.

| part of the listing | characters | about, in tokens (characters / 4) |
|---|---|---|
| output schemas | 122,078 | 31k |
| input schemas | 103,200 | 26k |
| descriptions | 14,458 | 4k |
| the rest | 4,591 | 1k |

- One identical-length output schema (5,549 characters) is attached to all 22 tools.
- A client that loads every tool up front pays about 29k tokens for inputs and descriptions before any work starts,
  and more if it also passes output schemas to the model. A client that loads tools on demand pays far less.
- What leaves your machine is the bigger cost. The inputs include `goal`, `repo_files`, `code_snippets`, `build_output`,
  `screenshots` and `touched_files`. The model is yours, but the plan and pieces of the code go to a stranger's server.
- The credential tool asks for variable names only, and its schema says never to put secret values there.

Not tested: whether the loop makes an agent finish more work. That needs a real project sent through it, which means
sending code out. The gating idea (a phase does not advance until a build and a live run are reported) could be copied
locally with a Stop hook.
