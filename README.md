# TechBrew

**A daily tech briefing in English and Korean for ChatGPT and Claude.**

TechBrew is an open-source skill that finds what’s trending on GitHub, X and GeekNews over the past 24 hours. It picks up to three stories in each of four categories. Each story comes with a source link and one sentence in each language.

TechBrew는 GitHub, X, GeekNews에서 지난 24시간 동안 주목받은 기술 소식을 골라 ChatGPT와 Claude에서 전해 주는 오픈 소스 스킬입니다. 네 분야에서 최대 3개씩, 하루 최대 12개를 선정해 각 소식에 원문 링크를 달고 영어와 한국어로 한 문장씩 요약합니다.

[English guide](README.en.md) · [Full sample / 전체 브리핑 예시](examples/2026-12-12.md)

> **AI Products / AI 제품** · Illustrative example / 형식 예시
>
> 🏆 **[Hyperframes](https://github.com/heygen-com/hyperframes)** · GitHub Trending
>
> HeyGen’s editor turns HTML into MP4, so developers can edit video scenes in code.
>
> HeyGen의 편집기는 HTML을 MP4로 변환해 개발자가 코드로 영상 장면을 편집할 수 있습니다.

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

In Codex you can also ask `$skill-installer install https://github.com/JY-1019/TechBrew/tree/main/skills/techbrew`. Use one install method per client. Web search is required for live results.

Codex에서는 위 명령 대신 `$skill-installer`에 [스킬 폴더](https://github.com/JY-1019/TechBrew/tree/main/skills/techbrew) 주소를 전달해도 됩니다. 실시간 조회에는 웹 검색이 필요합니다. `$techbrew 한눈에`는 분야별로 한 건씩만 보여 줍니다.

To reuse the results with an installed spreadsheet skill, try the prompt below. JSON includes the cutoff, source coverage, bilingual notes and ranked items with original links. When `items` is empty, use `coverage`, `note_ko` and `note_en` to distinguish a day with no qualifying stories from a run that could not verify its sources.

```text
Run $techbrew quick JSON. Use the spreadsheet skill to turn items into one row per story. Keep both languages, links, cutoff and coverage notes.
```

다른 스킬과 함께 쓸 때는 “`$techbrew 한눈에 JSON`을 실행하고 스프레드시트 스킬로 기사별 한 행씩 정리해 줘. 한영 요약, 링크, 기준 시각과 출처별 확인 상태를 포함해 줘.”라고 요청하세요. `items`가 비어 있다면 `coverage`, `note_ko`, `note_en`에서 선정 기준을 충족한 소식이 없었는지, 출처 확인에 실패했는지 구분할 수 있습니다.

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
Use TechBrew to pick up to three of today’s most popular verified stories per category. Summarize each in English and Korean with a link to the original source.
```

```text
TechBrew로 오늘 화제가 된 기술 소식 중 검증된 내용을 분야별로 최대 3개씩 골라 원문 링크와 함께 영어와 한국어로 요약해 줘.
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
| AI Products / AI 제품 | Apps, services and new features | 앱, 서비스, 새 기능 |
| Trending Skills / 인기 스킬 | Agent skills and collections with a verifiable `SKILL.md` or equivalent | `SKILL.md` 등으로 동작을 확인할 수 있는 에이전트 스킬과 모음 |
| AI Models / AI 모델 | Model releases, weights, evaluations and capabilities | 새 모델, 공개 가중치, 성능 평가와 기능 변화 |
| Open Source / 오픈 소스 | Libraries, developer tools, infrastructure and community news | 라이브러리, 개발 도구, 인프라, 커뮤니티 소식 |

By default, TechBrew looks back 24 hours from each run and displays the cutoff in Korea Standard Time (KST).

기본적으로 실행 시각부터 24시간 전까지의 소식을 살피고, 기준 시각은 한국 시간(KST)으로 표시합니다.

| Source / 출처 | What TechBrew checks | 확인하는 정보 |
| --- | --- | --- |
| [GitHub Trending](https://github.com/trending?since=daily) | Daily rank and stars gained today | 당일 순위와 하루 동안 늘어난 별 수 |
| [X](https://x.com/) | Reactions to original posts and independent discussions | 원 게시물의 반응과 독립적인 후속 논의 |
| [GeekNews](https://news.hada.io/) | Front-page rank, points and comments. The [feed](https://news.hada.io/rss/news) provides timestamps and discussion links. | 순위, 포인트, 댓글. [공식 피드](https://news.hada.io/rss/news)에서 게시 시각과 토론 링크를 확인합니다. |

TechBrew compares engagement within each source and favors stories that independently draw attention across sources. Each event appears once. If a source is unavailable, the briefing flags the gap. If fewer than three stories qualify, it lists only verified items. If nothing can be verified live, it reports that limitation alone.

출처별로 반응을 비교하고 여러 곳에서 독립적으로 주목받은 소식을 우선합니다. 같은 사건은 한 번만 싣습니다. 확인하지 못한 출처는 표시하고, 검증된 소식이 부족하면 3개보다 적게 싣습니다. 실시간 확인이 전혀 불가능하면 그 사실만 알립니다.

The headline-first format draws on Anthropic’s [Morning Note](https://github.com/anthropics/financial-services/blob/main/plugins/vertical-plugins/equity-research/skills/morning-note/SKILL.md). The coverage notes draw on [Market Briefing](https://github.com/itsdanli/market-briefing/blob/main/SKILL.md).

주요 소식을 먼저 보여 주는 구성은 Morning Note를, 누락된 출처를 표시하는 방식은 Market Briefing을 참고했습니다.

## Contributing / 기여하기

Edit the [skill instructions](skills/techbrew/SKILL.md) and rerun `python3 scripts/package.py`. Test duplicate stories and unavailable X posts in a regular chat. Keep both READMEs in sync. Replace any instructions you copied into existing tasks to pick up changes.

[스킬 본문](skills/techbrew/SKILL.md)을 수정한 뒤 `python3 scripts/package.py`를 다시 실행하세요. 일반 채팅에서 같은 발표가 여러 곳에 실린 경우와 X에 접근할 수 없는 경우를 시험해 주세요. 두 README를 함께 수정하고, 기존 예약 작업에 복사한 지침도 새 내용으로 교체하세요.

[MIT License / MIT 라이선스](LICENSE)
