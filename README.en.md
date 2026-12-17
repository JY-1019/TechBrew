# TechBrew

[한국어](README.md) · [Quick sample](examples/2026-12-17-quick.md) · [Full format](examples/2026-12-17.md) · [Skill instructions](skills/techbrew/SKILL.md)

TechBrew is a skill that turns the past 24 hours of GitHub trends and developer discussions into a briefing **in English and Korean**.
Start with the top three stories, then explore AI models, AI products, trending skills and open source with practical examples and links to the originals.

## Quick start

**ChatGPT or Claude** · To try it once, enable web search and paste the [skill instructions](skills/techbrew/SKILL.md) from `# TechBrew` to the end into a chat.

**Codex or Claude Code** · With [Node.js 22.20.0 or later](https://github.com/vercel-labs/skills/blob/main/package.json), run the [install command](https://www.skills.sh/docs/cli) for your client.

```sh
# Codex
npx skills add JY-1019/TechBrew \
  --skill techbrew -g -a codex
```

```sh
# Claude Code
npx skills add JY-1019/TechBrew \
  --skill techbrew -g -a claude-code
```

Once installed, enter a command in a chat with web search enabled.

| Output | Codex | Claude Code |
| --- | --- | --- |
| Full briefing · up to 12 stories | `$techbrew` | `/techbrew` |
| Quick read · one per category | `$techbrew quick` | `/techbrew quick` |
| JSON export | `$techbrew JSON` | `/techbrew JSON` |

## Reading the briefing

- **Quick** · Scan the top three names, then compare one story per category in a single table. Each row uses two short sentences per language to explain what changed and how you might use it. Follow the links to the original sources.
- **Full** · Start with the top three in a table. Each story below leads with why it matters now, followed by three sentences per language including a practical example and up to two dated sources.

In the table, `HN 335P` means 335 points on Hacker News. `GitHub #2 · +1,341★` means second on GitHub’s daily chart with 1,341 stars gained that day.

**Notable Remarks** closes the briefing with original links to comments from project leads or statements that sparked technical debate. The full briefing includes up to three remarks and quick mode includes up to one. Remarks are counted separately.

<details>
<summary>How selection and rankings work</summary>

TechBrew looks back 24 hours from the time you run it and displays the cutoff in Korea Standard Time (KST).

- [GitHub Trending](https://github.com/trending?since=daily) provides the daily rank across all languages and stars gained that day. `GitHub #3` means third on that chart.
- TechBrew checks posts and comments on [Hacker News](https://news.ycombinator.com/) and [GeekNews](https://news.hada.io/), user reports on [Reddit](https://www.reddit.com/) and original posts and replies on [X](https://x.com/). Each announcement counts once.
- The top three come from the stories in the briefing. Selection weighs daily rank, independent reports, technical debate and the impact of recent changes.
- Trending Skills gives GitHub rank extra weight and requires a distributed `SKILL.md` or equivalent definition. A skill pack counts once.

TechBrew leaves categories empty when evidence is scarce. It flags gaps in coverage and says when the reason for a spike in interest is unclear.

</details>

## Setup and integrations

<details>
<summary>Install with the Codex skill installer</summary>

You can use this prompt in Codex in place of the terminal command.

```text
$skill-installer install https://github.com/JY-1019/TechBrew/tree/main/skills/techbrew
```

</details>

<details>
<summary>Install a ZIP in ChatGPT or Claude</summary>

Build the package with Python 3.8 or later. It uses only the standard library.

```sh
git clone https://github.com/JY-1019/TechBrew.git
cd TechBrew
python3 scripts/package.py
```

GitHub’s **Download ZIP** contains the whole repository. Upload **`dist/techbrew.zip`** from the build step above.

- In [ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt), choose **Plugins → Skills → Add → Upload from your computer**.
- In [Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude), choose **Plugins → Add → Upload plugin**. In the older menu, use **Customize → Skills → + → Create skill → Upload a skill**.

Enable web search and ask “Give me today’s TechBrew briefing.”

Skill uploads depend on your plan and workspace settings. If the upload menu is missing, paste the contents of the generated `dist/techbrew.txt` into a chat with web search enabled.

</details>

<details>
<summary>Schedule a daily briefing</summary>

Set up a recurring task separately using an account with web search. No separate server or API key is required.

1. Create a task under **Scheduled → New task** in [ChatGPT on the web](https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt) or **Scheduled** in [Claude Cowork](https://claude.ai/scheduled-task).
2. Paste the [skill instructions](skills/techbrew/SKILL.md) from `# TechBrew` to the end into the task. If you [installed the skill in Cowork](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork), you can also ask “Use TechBrew for today’s full briefing.”
3. Choose a daily time, such as 8 AM in `Asia/Seoul`, save and check the next run.

If scheduling is unavailable, run the briefing in a regular chat. When you update the skill, replace any instructions copied into existing tasks.

</details>

<details>
<summary>Turn JSON into a spreadsheet</summary>

With a spreadsheet skill installed, try this prompt.

> Run `$techbrew quick JSON` and use the spreadsheet skill to create one row per story. Include both languages, why each story matters now, sources and dates. Put remarks on a separate sheet.

- `items` follows category order. Each story’s `top_rank` is its position in the top three (1–3) or `null`. The `signal` field holds the GitHub rank or another measure of attention.
- `why_now_ko` and `why_now_en` explain the timing. Each story has its own `mentions`. The briefing has a separate `remarks` list.
- If `items` is empty, check `coverage`, `note_ko` and `note_en` for source availability and the reason.

</details>

---

**Contributing** · After editing the [skill instructions](skills/techbrew/SKILL.md), rebuild with `python3 scripts/package.py` and check how the skill handles duplicate stories and unavailable X posts. Keep both READMEs in sync.

[MIT License](LICENSE) · Format inspired by [Morning Note](https://github.com/anthropics/financial-services/blob/main/plugins/vertical-plugins/equity-research/skills/morning-note/SKILL.md) and [Market Briefing](https://github.com/itsdanli/market-briefing/blob/main/SKILL.md)
