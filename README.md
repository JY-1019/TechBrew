# TechBrew

**A daily tech briefing in English and Korean for ChatGPT and Claude.**

TechBrew is an open-source skill that starts with the [GitHub Trending daily chart](https://github.com/trending?since=daily) and checks X and GeekNews for context. It opens with the top three stories, then covers AI models, AI products, agent skills and open source in that order. Each story includes the original link and three sentences per language explaining what it does, how it works and when you might use it.

TechBrew는 GitHub Trending의 일간 순위를 먼저 확인하고 X와 GeekNews에서 배경을 살핍니다. 오늘의 핵심 이슈 3건을 먼저 보여 주고 AI 모델, AI 제품, 인기 스킬, 오픈 소스 순으로 소개합니다. 각 소식에 원문 링크를 달고 무엇을 하는지, 어떻게 작동하는지, 언제 유용한지를 한국어와 영어로 각각 세 문장씩 설명합니다.

[English guide](README.en.md) · [Sample briefing / 브리핑 예시](examples/2026-12-17.md)

> **AI Products / AI 제품** · Illustrative example / 형식 예시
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

## Quick start / 빠른 시작

With [Node.js 22.20.0 or later](https://github.com/vercel-labs/skills/blob/main/package.json), install via the [Skills CLI](https://www.skills.sh/docs/cli). Choose your client below.

Node.js 22.20.0 이상에서 사용하는 앱에 맞는 명령 하나를 실행하세요.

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

Codex에서는 위 명령 대신 `$skill-installer`에 [스킬 폴더](https://github.com/JY-1019/TechBrew/tree/main/skills/techbrew) 주소를 전달해도 됩니다. 실시간 조회에는 웹 검색이 필요합니다. `$techbrew 한눈에`는 분야별로 한 건씩 골라 한국어와 영어로 각각 두 문장씩 설명합니다.

To reuse the results with an installed spreadsheet skill, try the prompt below. JSON keeps `items` in category order. Each item’s `top_rank` is its position in the opening list (1–3), or `null` for other stories. GitHub rank stays in `signal`. When `items` is empty, use `coverage`, `note_ko` and `note_en` to distinguish a day with no qualifying stories from a run that could not verify its sources.

```text
Run $techbrew quick JSON. Use the spreadsheet skill to turn items into one row per story. Keep both languages, why each story matters now, dated mentions, links, cutoff and coverage notes.
```

다른 스킬과 함께 쓸 때는 “`$techbrew 한눈에 JSON`을 실행하고 스프레드시트 스킬로 기사별 한 행씩 정리해 줘. 한영 요약, 지금 주목할 이유, 언급된 글과 날짜, 링크, 기준 시각과 출처별 확인 상태를 포함해 줘.”라고 요청하세요. JSON의 `items`는 본문 순서이며, `top_rank`는 핵심 이슈의 순번(1~3)이고 나머지는 `null`입니다. GitHub 순위는 `signal`에 표시합니다. `items`가 비어 있다면 `coverage`, `note_ko`, `note_en`에서 선정 기준을 충족한 소식이 없었는지, 출처 확인에 실패했는지 구분할 수 있습니다.

Both modes add **Why now** and **Mentions** after each explanation. Each item links to up to two dated posts, release notes or discussions (one in quick mode) and summarizes what each source says. If the reason for a spike is unknown, the briefing says so. JSON keeps the original fields and adds `why_now_ko`, `why_now_en` and `mentions` to each item. The array is empty when no mention can be verified.

전체와 한눈에 모드 모두 본문 아래에 **지금 주목할 이유**와 **언급된 곳**을 덧붙입니다. 최근 글이나 릴리스, 토론의 링크와 날짜, 발언 요지를 전체에서는 최대 2건, 한눈에에서는 최대 1건 제공합니다. 관심이 늘어난 이유가 불확실하면 그 점을 밝힙니다. JSON에는 항목마다 `why_now_ko`, `why_now_en`, `mentions`가 추가되며, 확인된 언급이 없으면 `mentions`는 빈 배열입니다.

## Get a daily briefing / 매일 브리핑 받기

Choose ChatGPT or Claude with web search enabled. Set up a recurring task once, even if you’ve installed the skill. You don’t need a separate server or API key.

웹 검색이 가능한 ChatGPT나 Claude에서 반복 작업을 한 번 설정하세요. 스킬을 설치해도 예약은 별도로 설정해야 합니다. 별도 서버나 API 키는 필요 없습니다.

### ChatGPT

1. Open [SKILL.md](skills/techbrew/SKILL.md) and copy everything from `# TechBrew` to the end.<br>
   `# TechBrew`부터 끝까지 복사하세요.
2. On the web, open **Scheduled → New task** and paste the instructions directly. Scheduled tasks can’t read files uploaded to a project.<br>
   ChatGPT 웹의 **Scheduled → New task**에 본문을 붙여 넣으세요. 예약 작업에서는 프로젝트에 올린 파일을 읽을 수 없습니다.
3. Choose a daily time, such as 8 AM in `Asia/Seoul`. Save and check the next run under Scheduled. To receive alerts, open **Settings → Notifications**.<br>
   원하는 시각에 매일 실행되도록 설정하고 저장하세요. 예를 들어 한국 시간 오전 8시로 정할 수 있습니다. Scheduled에서 다음 실행 시각을 확인하고 **Settings → Notifications**에서 알림을 설정할 수 있습니다.

[ChatGPT scheduling guide / 예약 작업 안내](https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt)

### Claude

Create a recurring task in [Claude Cowork → Scheduled](https://claude.ai/scheduled-task). If you’ve installed the skill, use either prompt below. Otherwise, paste the full instructions from `# TechBrew` to the end of [SKILL.md](skills/techbrew/SKILL.md).

Claude Cowork의 [Scheduled](https://claude.ai/scheduled-task)에서 반복 작업을 만드세요. 스킬을 설치했다면 아래 두 프롬프트 중 하나를 사용하세요. 설치하지 않았다면 [SKILL.md](skills/techbrew/SKILL.md)의 `# TechBrew`부터 끝까지 복사해 넣으세요.

```text
Use TechBrew for the full briefing. Lead with the top three stories by GitHub Trending priority, then cover AI models, AI products, skills and open source in that order. Explain each story in three sentences per language with an example and a source link. Add why it matters now and what dated sources say.
```

```text
TechBrew 전체 브리핑에서 GitHub 일간 순위를 우선해 이슈 TOP 3를 먼저 보여 줘. 본문은 AI 모델, AI 제품, 인기 스킬, 오픈 소스 순서로 정리해 줘. 각 소식에 원문 링크를 달고 한국어와 영어로 각각 세 문장씩 활용 예시와 함께 설명해 줘. 지금 주목할 이유와 최근에 언급된 글의 날짜, 링크, 요점도 덧붙여 줘.
```

Save a daily schedule, for example at 8 AM in `Asia/Seoul`, and check the next run. Each briefing appears in its own Cowork session.

매일 오전 8시(한국 시간)처럼 원하는 일정을 저장한 뒤 다음 실행 시각을 확인하세요. 브리핑은 실행할 때마다 새 Cowork 세션에 표시됩니다.

[Claude scheduling guide / 예약 작업 안내](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork)

## Build a ZIP for ChatGPT or Claude / ChatGPT·Claude용 ZIP 만들기

Build the skill with Python 3.8 or later. It uses only the standard library.

Python 3.8 이상에서 아래 명령으로 설치 파일을 만드세요. 외부 패키지는 필요 없습니다.

```sh
git clone https://github.com/JY-1019/TechBrew.git
cd TechBrew
python3 scripts/package.py
```

| File / 파일 | Usage | 용도 |
| --- | --- | --- |
| `dist/techbrew.zip` | Upload this skill package. GitHub’s **Download ZIP** includes the entire repository. | 설치할 때 이 파일을 업로드하세요. GitHub의 **Download ZIP**은 저장소 전체를 담습니다. |
| `dist/techbrew.txt` | Paste these instructions into a task or chat. | 예약 작업이나 일반 채팅에 붙여 넣을 지침입니다. |

| Service / 서비스 | Upload the ZIP / ZIP 설치 경로 |
| --- | --- |
| [ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) | Plugins → Skills → Add → Upload from your computer |
| [Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) | Plugins → Add → Upload plugin<br>or / 또는<br>Customize → Skills → + → Create skill → Upload a skill |

Enable web search and ask **“Give me today’s TechBrew briefing.”** Menus vary by plan and workspace settings. If scheduling is unavailable, paste the instructions into a regular chat for a single run.

웹 검색을 켜고 **“TechBrew로 오늘의 IT 트렌드 알려줘”**라고 요청하세요. 요금제나 관리자 설정에 따라 메뉴가 다를 수 있습니다. 예약 메뉴가 없다면 일반 채팅에 지침을 붙여 넣어 한 번 실행할 수 있습니다.

## How stories are selected / 소식 선정 기준

| Category / 분야 | Coverage | 선정 대상 |
| --- | --- | --- |
| AI Models / AI 모델 | Model releases, weights, evaluations and capabilities | 새 모델, 공개 가중치, 성능 평가와 기능 변화 |
| AI Products / AI 제품 | Apps, services and new features | 앱, 서비스, 새 기능 |
| Trending Skills / 인기 스킬 | Agent skills and collections with a verifiable `SKILL.md` or equivalent | `SKILL.md` 등으로 동작을 확인할 수 있는 에이전트 스킬과 모음 |
| Open Source / 오픈 소스 | Libraries, developer tools, infrastructure and community news | 라이브러리, 개발 도구, 인프라, 커뮤니티 소식 |

By default, TechBrew looks back 24 hours from each run and displays the cutoff in Korea Standard Time (KST).

기본적으로 실행 시각부터 24시간 전까지의 소식을 살피고, 기준 시각은 한국 시간(KST)으로 표시합니다.

| Source / 출처 | What TechBrew checks | 확인하는 정보 |
| --- | --- | --- |
| [GitHub Trending](https://github.com/trending?since=daily) | Daily rank and stars gained today | 당일 순위와 하루 동안 늘어난 별 수 |
| [X](https://x.com/) | Reactions to original posts and independent discussions | 원 게시물의 반응과 독립적인 후속 논의 |
| [GeekNews](https://news.hada.io/) | Front-page rank, points and comments. The [feed](https://news.hada.io/rss/news) provides timestamps and discussion links. | 순위, 포인트, 댓글. [공식 피드](https://news.hada.io/rss/news)에서 게시 시각과 토론 링크를 확인합니다. |

The **Top 3 Stories** list gives a linked headline in both languages for each pick. GitHub daily rank comes first. Verified stories from other sources fill any remaining places. If fewer than three stories qualify, the briefing explains the gap. A label such as `GitHub #3` means third on the unfiltered daily chart, even if the project is first in its category. Daily star gains and social engagement never override that order.

**Trending Skills** keeps the highest-ranked eligible skill repositories even if they appeared yesterday. If the first two are at GitHub #6 and #14, they keep those positions and a verified unranked skill can fill the third slot. A pack counts once. Its rank belongs to the pack, never to each skill inside it.

The full briefing aims for three stories per category, up to twelve in total. The opening headlines summarize those same stories. Within each category, ranked projects take the first slots. Other verified stories can fill the remaining places. Each event appears once. If the chart is stale or unavailable, TechBrew flags the gap and uses other verified signals without inventing ranks. If nothing qualifies, it explains why.

맨 위의 **오늘의 핵심 이슈 TOP 3**에는 변화나 영향을 한영 제목과 원문 링크로 보여 줍니다. GitHub 일간 순위를 우선하고, 빈자리는 다른 출처에서 검증한 소식으로 채웁니다. 세 건에 못 미치면 이유를 표시합니다. 분야에서 첫 번째로 소개해도 전체 언어 일간 순위가 3위라면 `GitHub #3`으로 표시합니다. 하루에 늘어난 별 수나 커뮤니티 반응으로 이 순서를 바꾸지 않습니다.

**인기 스킬**은 어제 소개했어도 오늘 GitHub 일간 순위에 오른 스킬 저장소를 순위대로 먼저 싣습니다. 예를 들어 전체 6위와 14위가 스킬 저장소라면 그 순위를 그대로 표시하고, 남은 한 자리만 순위가 확인되지 않은 다른 스킬로 채울 수 있습니다. 스킬 모음은 한 건으로 집계하며 개별 스킬에 모음의 순위를 붙이지 않습니다.

전체 브리핑은 분야별 3건씩 최대 12건입니다. 상단의 세 건은 본문에서 뽑아 별도로 집계하지 않습니다. 각 분야에서 순위에 오른 프로젝트를 먼저 선정하고 남은 자리에 검증된 다른 소식을 넣습니다. 같은 사건은 한 번만 다룹니다. 순위가 오래됐거나 확인할 수 없으면 그 사실을 알리고 다른 근거로 선정합니다. 기준을 충족하는 소식이 없으면 이유를 설명합니다.

The headline-first format draws on Anthropic’s [Morning Note](https://github.com/anthropics/financial-services/blob/main/plugins/vertical-plugins/equity-research/skills/morning-note/SKILL.md). The coverage notes draw on [Market Briefing](https://github.com/itsdanli/market-briefing/blob/main/SKILL.md).

주요 소식을 먼저 보여 주는 구성은 Morning Note를, 누락된 출처를 표시하는 방식은 Market Briefing을 참고했습니다.

## Contributing / 기여하기

Edit the [skill instructions](skills/techbrew/SKILL.md) and rerun `python3 scripts/package.py`. Test duplicate stories and unavailable X posts in a regular chat. Keep both READMEs in sync. Replace any instructions you copied into existing tasks to pick up changes.

[스킬 본문](skills/techbrew/SKILL.md)을 수정한 뒤 `python3 scripts/package.py`를 다시 실행하세요. 일반 채팅에서 같은 발표가 여러 곳에 실린 경우와 X에 접근할 수 없는 경우를 시험해 주세요. 두 README를 함께 수정하고, 기존 예약 작업에 복사한 지침도 새 내용으로 교체하세요.

[MIT License / MIT 라이선스](LICENSE)
