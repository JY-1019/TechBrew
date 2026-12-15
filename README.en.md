# TechBrew

**English** · [English + 한국어](README.md)

TechBrew is an open-source skill that brings the past 24 hours of tech news from GitHub, X and GeekNews into ChatGPT or Claude. Each briefing covers up to three stories per category, twelve in total. Every item has a source link, one sentence in Korean and one in English.

> **AI Products / AI 제품** · Illustrative example
>
> 🏆 **[Hyperframes](https://github.com/heygen-com/hyperframes)** · GitHub Trending
>
> HeyGen’s editor turns HTML into MP4, so developers can edit video scenes in code.
>
> HeyGen의 편집기는 HTML을 MP4로 변환해 개발자가 코드로 영상 장면을 편집할 수 있습니다.

[Read a full sample briefing](examples/2026-12-12.md)

## Quick start

With [Node.js 22.20.0 or later](https://github.com/vercel-labs/skills/blob/main/package.json), install via the [Skills CLI](https://www.skills.sh/docs/cli). Choose your client below.

```sh
# Codex
npx skills add JY-1019/TechBrew --skill techbrew -g -a codex

# Claude Code
npx skills add JY-1019/TechBrew --skill techbrew -g -a claude-code
```

| Client | Full briefing | One per category | Data for another skill |
| --- | --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `$techbrew` | `$techbrew quick` | `$techbrew JSON` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `/techbrew` | `/techbrew quick` | `/techbrew JSON` |

In Codex you can also ask `$skill-installer install https://github.com/JY-1019/TechBrew/tree/main/skills/techbrew`. Use one install method per client. Web search is required for live results.

To reuse the results with an installed spreadsheet skill, try the prompt below. JSON includes the cutoff, source coverage, bilingual notes and ranked items with original links. When `items` is empty, use `coverage`, `note_ko` and `note_en` to distinguish a day with no qualifying stories from a run that could not verify its sources.

```text
Run $techbrew quick JSON. Use the spreadsheet skill to turn items into one row per story. Keep both languages, links, cutoff and coverage notes.
```

## Get a daily briefing

Choose one of the options below using an account with web search. No separate server or API key is required. **Set up the schedule once, even if you install the skill.** Pick a time that works for you.

### ChatGPT

1. Open [SKILL.md](skills/techbrew/SKILL.md) and copy everything from `# TechBrew` to the end. Skip the name and description at the top.
2. In ChatGPT on the web, open **Scheduled → New task**. Paste the instructions directly into the task. Scheduled tasks cannot read files uploaded to a project.
3. Set the task to run daily, for example at 8 AM in `Asia/Seoul`, and save. Check the next run under Scheduled. To receive alerts, open **Settings → Notifications**.

[ChatGPT scheduling guide](https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt)

### Claude

1. Install the ZIP as described below or copy everything from `# TechBrew` to the end of [SKILL.md](skills/techbrew/SKILL.md).
2. Create a recurring task under [Scheduled](https://claude.ai/scheduled-task) in Claude Cowork. If you installed the skill, use the prompt below. Otherwise, paste the full instructions.

   ```text
   Use TechBrew to pick up to three of today’s most popular verified stories per category. Summarize each in English and Korean with a link to the original source.
   ```

3. Save a daily schedule, for example at 8 AM in `Asia/Seoul`. Check the next run time. Each briefing appears in its own Cowork session.

[Claude scheduling guide](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork)

## Build a ZIP for ChatGPT or Claude

Install the skill to reuse the instructions across chats. Build the ZIP from the repository root with Python 3.8 or later. It uses only the standard library.

```sh
git clone https://github.com/JY-1019/TechBrew.git
cd TechBrew
python3 scripts/package.py
```

- Upload `dist/techbrew.zip` to install the skill. GitHub's **Download ZIP** includes the entire repository and has a different layout.
- Copy the contents of `dist/techbrew.txt` into a scheduled task or regular chat. It contains the same instructions as the ZIP.

| Service | Where to upload the ZIP |
| --- | --- |
| [ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) | Plugins → Skills → Add → Upload from your computer |
| [Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) | Plugins → Add → Upload plugin or Customize → Skills → + → Create skill → Upload a skill |

After installation, enable web search and ask “Give me today's TechBrew briefing.” Menus vary by plan and workspace settings. If scheduling is unavailable, paste the instructions into a regular chat for a single run.

## How stories are selected

| Category | Coverage |
| --- | --- |
| AI Products | Apps, services and new user-facing features |
| Trending Skills | Reusable agent skills and collections with a verifiable `SKILL.md` or equivalent definition |
| AI Models | Releases, model weights, evaluations and capability changes |
| Open Source | Libraries, developer tools, infrastructure and community developments |

By default the briefing looks back 24 hours from each run and displays the cutoff in Korea Standard Time. The ranking draws on these signals.

- [GitHub Trending](https://github.com/trending?since=daily) provides daily placement and stars gained today.
- [X](https://x.com/) provides reactions to original posts and independent follow-up discussions.
- [GeekNews](https://news.hada.io/) provides front-page placement, points and comments. Its [official feed](https://news.hada.io/rss/news) supplies timestamps and discussion links.

TechBrew compares engagement within each source and favors independent attention across sources. Each event appears in only one category. The briefing flags coverage gaps and returns fewer than three items when evidence is thin. If live verification fails entirely, it reports that limitation alone.

The headline-first format draws on Anthropic’s [Morning Note](https://github.com/anthropics/financial-services/blob/main/plugins/vertical-plugins/equity-research/skills/morning-note/SKILL.md). The coverage notes draw on [Market Briefing](https://github.com/itsdanli/market-briefing/blob/main/SKILL.md).

## Contributing

Edit the [skill instructions](skills/techbrew/SKILL.md) and rerun `python3 scripts/package.py`. Try the result in a regular chat and check how it handles duplicate coverage and unavailable X posts. Keep both READMEs in sync. If you pasted instructions into an existing task, replace them to pick up changes.

[MIT License](LICENSE)
