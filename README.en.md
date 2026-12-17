# TechBrew

**English** · [English + 한국어](README.md)

TechBrew is an open-source skill that combines [GitHub Trending](https://github.com/trending?since=daily) with developer discussions on Hacker News, Reddit, GeekNews and X to select each day’s stories. It opens with the top three stories, then covers AI models, AI products, agent skills and open source in that order. Each story includes the original link and three sentences per language explaining what it does, how it works and when you might use it.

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
Run $techbrew quick JSON. Use the spreadsheet skill to turn items into one row per story and put remarks on a separate sheet. Keep both languages, why each story matters now, dated mentions, links, cutoff and coverage notes.
```

Both modes add **Why now** and **Mentions** after each explanation. Each item links to up to two dated posts, release notes or discussions (one in quick mode) and summarizes what each source says. If the reason for a spike is unknown, the briefing says so. JSON keeps the original fields and adds `why_now_ko`, `why_now_en` and `mentions` to each item. The array is empty when no mention can be verified.

### Notable Remarks

After Open Source, TechBrew summarizes up to three remarks from the same 24 hours, or one in quick mode. It links the original statement and either the speaker’s verified project role or a substantive independent response. Each summary distinguishes personal views, proposals and adopted decisions. Remarks stay outside the Top 3 and story count. JSON adds a separate `remarks` array, empty when no remarks qualify.

> **Historical example**
>
> **Daniel Stenberg** · [curl project lead](https://curl.se/docs/governance.html) · [Personal blog · 2026-01-26 KST](https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/)
>
> Stenberg announced that curl would end its bug bounty program on January 31. He said the team hoped removing cash rewards would reduce the time maintainers spent investigating unfounded reports.
>
> Stenberg는 curl이 1월 31일에 보안 취약점 신고 포상 제도를 종료한다고 발표했습니다. 그는 금전적 보상을 없애면 메인테이너가 근거 없는 신고를 검토하는 데 쓰는 시간을 줄일 수 있을 것으로 기대했습니다.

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
   Use TechBrew for the full briefing. Weigh GitHub Trending alongside developer discussions, giving GitHub extra weight for skills. Lead with the top three stories, then cover AI models, AI products, skills and open source in that order. Explain each story in three sentences per language with an example and a source link. Add why it matters now and what dated sources say. Close with notable maintainer comments and debated statements, linking the originals.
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
- [Hacker News](https://news.ycombinator.com/) highlights projects on the front page and [Show HN](https://news.ycombinator.com/show), with technical comments in the threads.
- [Reddit](https://www.reddit.com/) communities such as [r/LocalLLaMA](https://www.reddit.com/r/LocalLLaMA/) and [r/programming](https://www.reddit.com/r/programming/) offer field reports, comparisons and reproducible limitations.

TechBrew weighs GitHub daily rank and star gains alongside independent field reports, technical debate and the impact of recent changes. It applies the same judgment within each category and across the **Top 3 Stories**. Cross-posts of one announcement count once. When a discussion tips the balance, **Why now** explains the finding and **Mentions** links to the original.

GitHub rank carries extra weight for **Trending Skills** and breaks close calls. For example, a skill outside the chart can lead if developers independently reproduce a fix in production. A viral launch post alone carries little weight. A pack counts once, and its rank belongs to the pack. `GitHub #3` always means third on the unfiltered daily chart, regardless of its place in the briefing.

The full briefing aims for three stories per category, up to twelve in total. The opening headlines summarize those same stories. TechBrew flags gaps in coverage, uses the evidence it can verify and explains any shortfall in the top three. JSON includes `hackernews` and `reddit` alongside `github`, `x` and `geeknews` in `coverage`.

The headline-first format draws on Anthropic’s [Morning Note](https://github.com/anthropics/financial-services/blob/main/plugins/vertical-plugins/equity-research/skills/morning-note/SKILL.md). The coverage notes draw on [Market Briefing](https://github.com/itsdanli/market-briefing/blob/main/SKILL.md).

## Contributing

Edit the [skill instructions](skills/techbrew/SKILL.md) and rerun `python3 scripts/package.py`. Try the result in a regular chat and check how it handles duplicate coverage and unavailable X posts. Keep both READMEs in sync. If you pasted instructions into an existing task, replace them to pick up changes.

[MIT License](LICENSE)
