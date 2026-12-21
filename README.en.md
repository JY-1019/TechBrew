# TechBrew

[한국어](README.md) · [Quick start](#quick-start) · [Skill instructions](skills/techbrew/SKILL.md)

TechBrew is a skill that summarizes the past 24 hours of AI and open source news **in English and Korean**, drawing on GitHub Trending and developer discussions.

## Sample output

`$techbrew quick` · 2026-12-17 22:39 KST · Briefing excerpt

**TOP 3** 🏆 [Matt’s Skills](https://github.com/mattpocock/skills) ② [Opensky](https://github.com/saadkamal/opensky) ③ [Gemini](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/)

| 분야 · 반응 | 핵심 변화와 활용 / What it means |
| --- | --- |
| **AI 모델** · [HN 335P](https://news.ycombinator.com/item?id=50925298) | **[Gemini Live Duplex 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/)** · 말하면서도 음성과 영상을 이해합니다. 설명 도중 풀이를 보여 주며 질문할 수 있습니다.<br>*It listens and watches as it speaks. You can show your work and ask a question mid-answer.* |
| **AI 제품** · [HN 551P](https://news.ycombinator.com/item?id=50920909) | **[Opensky 0.9.0](https://github.com/saadkamal/opensky/releases/tag/v0.9.0)** · Mac과 Windows에서 음성 인식을 기본 지원합니다. 설치 직후 말로 앱을 열 수 있습니다.<br>*Voice input is built in on Mac and Windows. You can launch apps by voice right away.* |
| **인기 스킬** · [GitHub #2 · +1,341★](https://github.com/trending?since=daily) | **[Matt Pocock’s Skills](https://github.com/mattpocock/skills)** · Wayfinder가 계획 속 [미정 항목을 되묻습니다](https://github.com/mattpocock/skills/pull/1621). 예를 들어 환불 기준이 정해져야 결제 계획을 마칩니다.<br>*Wayfinder checks for pending decisions. An unresolved refund policy can keep a checkout plan open.* |
| **오픈 소스** · [HN 238P](https://news.ycombinator.com/item?id=50928992) | **[PgBouncer 1.26.2](https://www.pgbouncer.org/changelog.html#pgbouncer-126x)** · 여러 앱이 PostgreSQL 연결을 재사용하도록 돕습니다. [이전 사용자의 권한이 남는지 검사하자는 제안](https://news.ycombinator.com/item?id=50934471)이 나왔습니다.<br>*Apps can reuse PostgreSQL connections. A developer proposed testing for leftover user permissions.* |

[Read the complete quick briefing](examples/2026-12-17-quick.md) · [Full briefing example](examples/2026-12-17.md)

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
