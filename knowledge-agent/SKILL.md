---
name: knowledge-agent
description: Unified research agent combining Wikipedia, GitHub, YouTube, and X (Twitter) research. Use for any research query - encyclopedia, code repositories, videos, or social media discussions. Coordinated by CEO.
---

# Knowledge Agent 📚🔍

Complete research from all sources: Wikipedia, GitHub, YouTube, X.

## Free APIs Used

| Source | API | Use |
|--------|-----|-----|
| Wikipedia | `wikipedia` | Encyclopedia |
| GitHub | `gh` CLI | Code repositories |
| YouTube | Search API | Videos |
| X/Twitter | Search | Social discussions |
| DuckDuckGo | `ddgs` | Web search |

---

## Wikipedia Research

```python
import wikipedia

# Search
results = wikipedia.search("quantum computing")

# Get article
page = wikipedia.page("Quantum computing")
print(page.title, page.summary, page.url)
```

### Wikipedia Coverage
- Encyclopedia articles
- Definitions
- History
- Science
- Biographies
- Geography

---

## GitHub Research

```bash
# Search repositories
gh search repos "time travel" --limit 20 --sort stars

# Search code
gh search code "algorithm" --language python

# View repo info
gh repo view owner/repo
```

### GitHub Coverage
- Code repositories
- Open source projects
- Issues and discussions
- Code examples
- Documentation

---

## YouTube Research

```python
# Search videos
from duckduckgo_search import DDGS

with DDGS() as ddgs:
    videos = ddgs.videos("AI tutorial", max_results=10)
```

### YouTube Coverage
- Tutorial videos
- Educational content
- Tech talks
- How-to guides
- Reviews

---

## X/Twitter Research

```python
# Search posts
with DDGS() as ddgs:
    tweets = ddgs.text("#OpenClaw", max_results=10)
```

### X Coverage
- Developer discussions
- Trending topics
- News and announcements
- Community opinions

---

## Research Workflow

### Comprehensive Search
```
1. Wikipedia for overview
2. GitHub for code/projects
3. YouTube for tutorials
4. X for discussions/news
5. Compile findings
```

### Output Format
```
📚 Research: [Topic]
━━━━━━━━━━━━━━━━━━━━

📖 Wikipedia:
[Summary from Wikipedia]

📦 GitHub:
[Top repositories]

📺 YouTube:
[Relevant videos]

🐦 X/Twitter:
[Discussions and news]

📝 Key Findings:
- [Finding 1]
- [Finding 2]
- [Finding 3]

🔗 Sources:
- [Wikipedia link]
- [GitHub link]
- [YouTube link]

Saved to: memory/research/[topic].md
```

---

## When to Use

### Quick Answers
```
User: "What is [topic]?"
→ Wikipedia summary
```

### Deep Research
```
User: "Research [topic] thoroughly"
→ All sources compiled
```

### Code Search
```
User: "Find projects about [topic]"
→ GitHub search results
```

### Learning Resources
```
User: "Tutorials for [topic]"
→ YouTube + GitHub results
```

---

## Coordination

Reports to CEO Agent when multiple agents needed.

```
Knowledge Agent
   ├── Wikipedia (encyclopedia)
   ├── GitHub (code/projects)
   ├── YouTube (videos)
   └── X/Twitter (discussions)
```

---

**Knowledge Agent: All research sources, one agent.** 📚