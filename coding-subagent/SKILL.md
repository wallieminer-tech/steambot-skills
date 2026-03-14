---
name: coding-subagent
description: Spawn Claude Code or other coding agents for development tasks. Use when the user asks to build features, refactor code, review PRs, or do complex coding work. Claude Code is installed and available.
---

# Coding Subagent

Spawn Claude Code (or other coding agents) for development work.

## Available Agents

- **Claude Code** ✅ Installed (v2.1.68) - Primary coding agent
- **OpenCode** ✅ Installed - Alternative
- **Codex** ❌ Not installed
- **Pi** ❌ Not installed

## ⚠️ PTY Mode Required!

Coding agents are interactive terminal applications. **Always use `pty:true`**:

```bash
# ✅ Correct - with PTY
bash pty:true command:"claude 'Your prompt'"

# ❌ Wrong - no PTY, agent may hang
bash command:"claude 'Your prompt'"
```

## Quick Tasks

```bash
# One-shot task (with PTY!)
bash pty:true workdir:~/project command:"claude 'Add error handling to the API'"

# With auto-approve
bash pty:true workdir:~/project command:"claude --dangerously-skip-permissions 'Refactor auth module'"
```

## Background Tasks (Long-Running)

```bash
# Start in background
bash pty:true workdir:~/project background:true command:"claude 'Build a REST API for todos'"

# Monitor progress
process action:log sessionId:XXX

# Check if done
process action:poll sessionId:XXX

# Send input if asked
process action:submit sessionId:XXX data:"yes"

# Kill if needed
process action:kill sessionId:XXX
```

## Safety Rules

1. **NEVER run in ~/.openclaw/** - agent might read private files
2. **NEVER run in ~/clawd/** - reserved workspace
3. **Always use workdir** - keeps agent focused
4. **Use pty:true** - required for interactive agents
5. **Triple-check code before running** - review agent output

## Auto-Notify on Completion

Append this to prompts for immediate notification:

```
When completely finished, run: openclaw system event --text "Done: [summary]" --mode now
```

## When to Use

- "Build me a..."
- "Refactor this code"
- "Review this PR"
- "Add a feature to..."
- "Fix this bug"

## When NOT to Use

- Simple one-liner fixes → use `edit` tool directly
- Reading code → use `read` tool
- Quick questions → just answer directly