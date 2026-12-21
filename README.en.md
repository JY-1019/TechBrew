# TechBrew

[한국어](README.md) · [Quick start](#quick-start) · [Skill instructions](skills/techbrew/SKILL.md)

TechBrew is a skill that summarizes the past 24 hours of AI and open source news **in English and Korean**, drawing on GitHub Trending and developer discussions.

## Sample output

`$techbrew quick` · 2026-12-21 · 11:25 KST · 24h · 4 stories

### 🔥 오늘의 TOP 3 / Top 3 Stories

#### 🥇 [Google GNM](https://github.com/google/GNM/tree/main/gnm/prediction) · AI 모델 / AI Models

**한 사용자의 실험에서 3D 얼굴 복원 시간이 약 140초에서 31초로 줄었습니다.**<br>
Google GNM은 사진 한 장에서 얼굴의 모양과 표정을 3D로 복원합니다. 개발자는 같은 컴퓨터에서 얼굴 모형을 맞추는 계산을 CPU와 NVIDIA L4 GPU로 각각 처리하고 예열 후 전체 시간을 비교했습니다.

***One tester cut 3D face reconstruction time from about 140 seconds to 31.***<br>
*Google GNM reconstructs facial shape and expression from a single photo. The developer moved the fitting step to an NVIDIA L4 GPU and compared processing times after warm-up on the same machine.*

[GitHub #1 · +1,240★](https://github.com/trending?since=daily) · [실험 결과 / Benchmark](https://github.com/google/GNM/issues/391#issuecomment-7891973868)

#### 🥈 [TypeScript 7.1](https://devblogs.microsoft.com/typescript/announcing-typescript-7-1/#content-mappers) · 오픈 소스 / Open Source

**SQL 쿼리를 바꿔 생긴 타입 오류를 실행 전에 찾을 수 있습니다.**<br>
TypeScript 7.1의 Content Mapper는 외부 파일의 내용을 타입 검사에 활용합니다. SQL용 매퍼를 연결하면 쿼리에서 열 이름을 바꿨을 때 예전 이름을 쓰는 코드에 오류가 표시됩니다.

***TypeScript can flag code that a SQL change would break.***<br>
*Content Mappers in TypeScript 7.1 let the type checker read other file formats. With a SQL mapper, renaming a column in a query flags code that still uses the old name.*

[HN 549P](https://news.ycombinator.com/item?id=50974454) · [SQL 예시 / Demo · 2026-12-20](https://colinhacks.com/essays/typescript-content-mappers)

#### 🥉 [Cinetic](https://github.com/Leonxlnx/cinetic) · 인기 스킬 / Trending Skills

**영상 검토 화면에서 마지막 0.6초가 빠지는 문제에 수정안이 나왔습니다.**<br>
Cinetic은 코딩 에이전트로 영상을 만들고 주요 장면을 한 장에 모아 검토하는 스킬입니다. 한 기여자가 3초짜리 영상으로 문제를 재현하고, 마지막 장면까지 담도록 프레임 추출 간격을 조절하는 방안을 제안했습니다.

***A proposed fix would restore the missing final 0.6 seconds of a video preview.***<br>
*Cinetic helps coding agents create videos and lay out selected frames on a single sheet for review. A contributor reproduced the issue with a three-second clip and proposed spacing the frames farther apart to include the ending.*

[GitHub #3 · +1,369★](https://github.com/trending?since=daily) · [수정 제안 / Pull request](https://github.com/Leonxlnx/cinetic/pull/37)

### 분야별 주요 소식 / By category

| 분야 / Category | 활용과 세부 내용 / Practical details |
| --- | --- |
| **AI 모델** | **[Google GNM](https://github.com/google/GNM/tree/main/gnm/prediction)** · GPU로 계산을 옮긴 뒤에도 CPU가 이미지를 전처리하는 데 전체 31초 중 약 13초가 걸렸습니다.<br>*CPU preprocessing still took about 13 of the 31 seconds.* |
| **AI 제품** · [GitHub #4 · +57★](https://github.com/trending?since=daily) | **[AG-UI](https://github.com/ag-ui-protocol/ag-ui)** · Google ADK와 연동한 채팅에서 답변을 중단하고 바로 다시 물으면 다음 요청이 알림 없이 끝날 수 있습니다. 이전 요청의 취소가 다음 답변에 영향을 주지 않도록 하는 [수정안](https://github.com/ag-ui-protocol/ag-ui/pull/3707)이 검토 중입니다.<br>*In Google ADK chats, stopping a reply and immediately asking again can silently end the next request. A proposed fix isolates the second request from the cancellation.* |
| **인기 스킬** | **[Cinetic](https://github.com/Leonxlnx/cinetic)** · 제안대로 초당 15장 대신 12장을 뽑으면 36칸에 3초 분량이 모두 들어갑니다.<br>*Sampling 12 frames per second instead of 15 would fit all three seconds into 36 slots.* |
| **오픈 소스** | **[TypeScript 7.1](https://devblogs.microsoft.com/typescript/announcing-typescript-7-1/#content-mappers)** · 가져온 SQL 파일을 실제로 실행하려면 별도 로더나 번들러 플러그인이 필요합니다.<br>*Running the SQL import requires a loader or bundler plugin.* |

[Read the remarks and coverage notes](examples/2026-12-21-quick.md) · [Full briefing example](examples/2026-12-17.md)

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

Each top story opens with a headline, explains what changed and who benefits in Korean and English, and links to the original source.

- **Quick** · Read two sentences per language for each top story. The table below covers one story per category and adds a practical tip or caveat for stories already featured.
- **Full** · Read three sentences per language and the reason each top story was selected. The category sections give practical examples and up to two dated sources per story.

`HN 549P` means 549 points on Hacker News. `GitHub #1 · +1,240★` means first on GitHub’s daily chart with 1,240 stars gained that day. Figures reflect the time of the briefing.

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
