# TechBrew

**English** · [English + 한국어](README.md)

TechBrew is an open-source skill that starts with the [GitHub Trending daily chart](https://github.com/trending?since=daily) and checks X and GeekNews for context. It opens with the top three stories, then covers AI models, AI products, agent skills and open source in that order. Each story includes the original link and three sentences per language explaining what it does, how it works and when you might use it.

> **AI Products / AI 제품** · Illustrative example
>
> **[HyperFrames](https://github.com/heygen-com/hyperframes)** · [GitHub #3 · +2,118 ★ on Dec 17, 2026](examples/2026-12-17.md)
>
> HyperFrames lets developers create videos using familiar web tools. It renders scenes built with HTML, CSS and JavaScript as MP4 files. A team could reuse a product demo by replacing the screenshots and captions for each release.
>
> HyperFrames는 개발자가 익숙한 웹 기술로 영상을 만들 수 있는 편집기입니다. HTML, CSS, JavaScript로 구성한 장면을 MP4 파일로 변환합니다. 제품 데모를 한 번 만들어 두면 새 버전을 출시할 때 화면과 자막만 바꿔 재사용할 수 있습니다.
>
> **Why now / 지금 주목할 이유** · A change merged on December 17 could shorten waits when recording edits in large projects. / 12월 17일 병합된 변경으로 대규모 프로젝트의 편집 기록 대기 시간이 줄어들 수 있습니다.
>
> **Mentions / 언급된 곳** · [GitHub · miguel-heygen · PR #10344 · 2026-12-17](https://github.com/heygen-com/hyperframes/pull/10344) — The author explains how the editor skips unchanged files when it can track changes. / 작성자는 파일 변경을 감지할 수 있을 때 수정한 파일만 확인하는 방식을 설명했습니다.

[Read a sample briefing](examples/2026-12-17.md)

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

In Codex you can also ask `$skill-installer install https://github.com/JY-1019/TechBrew/tree/main/skills/techbrew`. Use one install method per client. Web search is required for live results. Quick mode keeps one story per category with two sentences per language.

To reuse the results with an installed spreadsheet skill, try the prompt below. JSON keeps `items` in category order. Each item’s `top_rank` is its position in the opening list (1–3), or `null` for other stories. GitHub rank stays in `signal`. When `items` is empty, use `coverage`, `note_ko` and `note_en` to distinguish a day with no qualifying stories from a run that could not verify its sources.

```text
Run $techbrew quick JSON. Use the spreadsheet skill to turn items into one row per story. Keep both languages, why each story matters now, dated mentions, links, cutoff and coverage notes.
```

Both modes add **Why now** and **Mentions** after each explanation. Each item links to up to two dated posts, release notes or discussions (one in quick mode) and summarizes what each source says. If the reason for a spike is unknown, the briefing says so. JSON keeps the original fields and adds `why_now_ko`, `why_now_en` and `mentions` to each item. The array is empty when no mention can be verified.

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
   Use TechBrew for the full briefing. Lead with the top three stories by GitHub Trending priority, then cover AI models, AI products, skills and open source in that order. Explain each story in three sentences per language with an example and a source link. Add why it matters now and what dated sources say.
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
| AI Models | Releases, model weights, evaluations and capability changes |
| AI Products | Apps, services and new user-facing features |
| Trending Skills | Reusable agent skills and collections with a verifiable `SKILL.md` or equivalent definition |
| Open Source | Libraries, developer tools, infrastructure and community developments |

By default the briefing looks back 24 hours from each run and displays the cutoff in Korea Standard Time. The ranking draws on these signals.

- [GitHub Trending](https://github.com/trending?since=daily) provides daily placement and stars gained today.
- [X](https://x.com/) provides reactions to original posts and independent follow-up discussions.
- [GeekNews](https://news.hada.io/) provides front-page placement, points and comments. Its [official feed](https://news.hada.io/rss/news) supplies timestamps and discussion links.

The **Top 3 Stories** list gives a linked headline in both languages for each pick. GitHub daily rank comes first. Verified stories from other sources fill any remaining places. If fewer than three stories qualify, the briefing explains the gap. A label such as `GitHub #3` means third on the unfiltered daily chart, even if the project is first in its category. Daily star gains and social engagement never override that order.

**Trending Skills** keeps the highest-ranked eligible skill repositories even if they appeared yesterday. If the first two are at GitHub #6 and #14, they keep those positions and a verified unranked skill can fill the third slot. A pack counts once. Its rank belongs to the pack, never to each skill inside it.

The full briefing aims for three stories per category, up to twelve in total. The opening headlines summarize those same stories. Within each category, ranked projects take the first slots. Other verified stories can fill the remaining places. Each event appears once. If the chart is stale or unavailable, TechBrew flags the gap and uses other verified signals without inventing ranks. If nothing qualifies, it explains why.

The headline-first format draws on Anthropic’s [Morning Note](https://github.com/anthropics/financial-services/blob/main/plugins/vertical-plugins/equity-research/skills/morning-note/SKILL.md). The coverage notes draw on [Market Briefing](https://github.com/itsdanli/market-briefing/blob/main/SKILL.md).

## Contributing

Edit the [skill instructions](skills/techbrew/SKILL.md) and rerun `python3 scripts/package.py`. Try the result in a regular chat and check how it handles duplicate coverage and unavailable X posts. Keep both READMEs in sync. If you pasted instructions into an existing task, replace them to pick up changes.

[MIT License](LICENSE)
