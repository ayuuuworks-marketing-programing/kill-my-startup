# Kill My Startup (`kill-my-startup`)

> **Let 20 ruthless AI buyers destroy your startup idea before you waste 6 months building it.**

An adversarial **Synthetic Market & Go-To-Market (GTM) Simulator** built as a free, open-source Agent Skill for **Claude Code**, **Antigravity**, and any agent supporting `SKILL.md`.

Standard LLMs are trained to be polite yes-men. Ask ChatGPT "Will my startup idea work?" and it will cheer you on while you burn your savings. **`kill-my-startup`** fixes that by forcing the agent to:

1. **Spawn 20 Adversarial Buyer Personas** — weighted to reflect real-world market friction (40% indifferent scrollers, 30% budget-constrained/competitor loyalists, 20% skeptics, 10% early adopters).
2. **Run a Deterministic + Monte Carlo Python Funnel Simulator** — using real-world CPM, CTR, and conversion benchmarks for your chosen market (`us_eu`, `india_tier1`, `india_tier2_3`, `global`) and channel.
3. **Deliver a Brutal `GO / PIVOT / KILL` Verdict** — backed by simulated CAC, ROAS, net profit/loss, and a **Graveyard Report** quoting the exact reasons personas refused to buy.

---

## Installation

### Claude Code
Clone the repo into your global or project `.claude/skills/` directory:
```bash
git clone https://github.com/YOUR_USERNAME/kill-my-startup.git ~/.claude/skills/kill-my-startup
```

### Antigravity / Other Agents
Clone the repo into your workspace's skills folder (e.g., `.agent/skills/kill-my-startup` or `~/.antigravity/skills/kill-my-startup`).

## Requirements
- **Python 3.8+** (uses only the Python standard library — zero `pip install` required).

## Usage
Once installed, trigger the skill with a prompt like:
> "Kill my startup idea: a ₹999/month AI resume builder for freshers in India. My marketing budget is ₹25,000 on Meta Ads."

Or test a US SaaS idea:
> "Run kill-my-startup on a $29/mo Chrome extension that summarizes Slack threads for remote engineering managers. Budget: $1,500 on Google Search."

## License
MIT — Free to use, fork, and modify.
