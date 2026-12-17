# TechBrew

**A daily tech briefing in English and Korean for ChatGPT and Claude.**

TechBrew is an open-source skill that combines [GitHub Trending](https://github.com/trending?since=daily) with developer discussions on Hacker News, Reddit, GeekNews and X to select each day’s stories. It opens with the top three stories, then covers AI models, AI products, agent skills and open source in that order. Each story includes the original link and three sentences per language explaining what it does, how it works and when you might use it.

TechBrew는 GitHub Trending 일간 순위와 Hacker News, Reddit, GeekNews, X의 개발자 토론을 종합해 매일 소식을 고릅니다. 오늘의 핵심 이슈 3건을 먼저 보여 주고 AI 모델, AI 제품, 인기 스킬, 오픈 소스 순으로 소개합니다. 각 소식에 원문 링크를 달고 무엇을 하는지, 어떻게 작동하는지, 언제 유용한지를 한국어와 영어로 각각 세 문장씩 설명합니다.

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
Run $techbrew quick JSON. Use the spreadsheet skill to turn items into one row per story and put remarks on a separate sheet. Keep both languages, why each story matters now, dated mentions, links, cutoff and coverage notes.
```

다른 스킬과 함께 쓸 때는 “`$techbrew 한눈에 JSON`을 실행하고 스프레드시트 스킬로 기사별 한 행씩 정리하고 발언은 별도 시트에 넣어 줘. 한영 요약, 지금 주목할 이유, 언급된 글과 날짜, 링크, 기준 시각과 출처별 확인 상태를 포함해 줘.”라고 요청하세요. JSON의 `items`는 본문 순서이며, `top_rank`는 핵심 이슈의 순번(1~3)이고 나머지는 `null`입니다. GitHub 순위는 `signal`에 표시합니다. `items`가 비어 있다면 `coverage`, `note_ko`, `note_en`에서 선정 기준을 충족한 소식이 없었는지, 출처 확인에 실패했는지 구분할 수 있습니다.

Both modes add **Why now** and **Mentions** after each explanation. Each item links to up to two dated posts, release notes or discussions (one in quick mode) and summarizes what each source says. If the reason for a spike is unknown, the briefing says so. JSON keeps the original fields and adds `why_now_ko`, `why_now_en` and `mentions` to each item. The array is empty when no mention can be verified.

전체와 한눈에 모드 모두 본문 아래에 **지금 주목할 이유**와 **언급된 곳**을 덧붙입니다. 최근 글이나 릴리스, 토론의 링크와 날짜, 발언 요지를 전체에서는 최대 2건, 한눈에에서는 최대 1건 제공합니다. 관심이 늘어난 이유가 불확실하면 그 점을 밝힙니다. JSON에는 항목마다 `why_now_ko`, `why_now_en`, `mentions`가 추가되며, 확인된 언급이 없으면 `mentions`는 빈 배열입니다.

### Notable Remarks / 주목할 발언

After Open Source, TechBrew summarizes up to three remarks from the same 24 hours, or one in quick mode. It links the original statement and either the speaker’s verified project role or a substantive independent response. Each summary distinguishes personal views, proposals and adopted decisions. Remarks stay outside the Top 3 and story count. JSON adds a separate `remarks` array, empty when no remarks qualify.

오픈 소스 아래 **주목할 발언**에서 같은 24시간 안에 나온 발언을 최대 3건, 한눈에 모드에서는 1건까지 소개합니다. 발언 원문과 함께 프로젝트에서 확인한 발언자의 역할이나 구체적인 반론·토론을 연결합니다. 개인 의견, 제안, 확정된 결정을 구분하고 TOP 3나 소식 수에는 포함하지 않습니다. JSON의 별도 `remarks` 배열은 확인된 발언이 없으면 비어 있습니다.

> **Historical example / 과거 발언 예시**
>
> **Daniel Stenberg** · [curl project lead](https://curl.se/docs/governance.html) · [Personal blog · 2026-01-26 KST](https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/)
>
> Stenberg announced that curl would end its bug bounty program on January 31. He said the team hoped removing cash rewards would reduce the time maintainers spent investigating unfounded reports.
>
> Stenberg는 curl이 1월 31일에 보안 취약점 신고 포상 제도를 종료한다고 발표했습니다. 그는 금전적 보상을 없애면 메인테이너가 근거 없는 신고를 검토하는 데 쓰는 시간을 줄일 수 있을 것으로 기대했습니다.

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
Use TechBrew for the full briefing. Weigh GitHub Trending alongside developer discussions, giving GitHub extra weight for skills. Lead with the top three stories, then cover AI models, AI products, skills and open source in that order. Explain each story in three sentences per language with an example and a source link. Add why it matters now and what dated sources say. Close with notable maintainer comments and debated statements, linking the originals.
```

```text
TechBrew 전체 브리핑에서 GitHub 일간 순위와 개발 커뮤니티 토론을 종합해 이슈 TOP 3를 먼저 보여 줘. 스킬은 GitHub 순위에 특히 비중을 둬. 본문은 AI 모델, AI 제품, 인기 스킬, 오픈 소스 순서로 정리해 줘. 각 소식에 원문 링크를 달고 한국어와 영어로 각각 세 문장씩 활용 예시와 함께 설명해 줘. 지금 주목할 이유와 최근에 언급된 글의 날짜, 링크, 요점도 덧붙여 줘. 마지막에는 주요 메인테이너의 발언과 논쟁이 된 발언을 원문 링크와 함께 요약해 줘.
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
| [Hacker News](https://news.ycombinator.com/) | Front page, [Show HN](https://news.ycombinator.com/show) and technical comments | 첫 화면과 Show HN의 프로젝트, 기술 토론 |
| [Reddit](https://www.reddit.com/) | Field reports and comparisons in communities such as [r/LocalLLaMA](https://www.reddit.com/r/LocalLLaMA/) and [r/programming](https://www.reddit.com/r/programming/) | 개발자들이 직접 사용해 본 결과와 비교, 재현 가능한 한계 |

TechBrew weighs GitHub daily rank and star gains alongside independent field reports, technical debate and the impact of recent changes. It applies the same judgment within each category and across the **Top 3 Stories**. Cross-posts of one announcement count once. When a discussion tips the balance, **Why now** explains the finding and **Mentions** links to the original.

GitHub rank carries extra weight for **Trending Skills** and breaks close calls. For example, a skill outside the chart can lead if developers independently reproduce a fix in production. A viral launch post alone carries little weight. A pack counts once, and its rank belongs to the pack. `GitHub #3` always means third on the unfiltered daily chart, regardless of its place in the briefing.

The full briefing aims for three stories per category, up to twelve in total. The opening headlines summarize those same stories. TechBrew flags gaps in coverage, uses the evidence it can verify and explains any shortfall in the top three. JSON includes `hackernews` and `reddit` alongside `github`, `x` and `geeknews` in `coverage`.

TechBrew는 GitHub 일간 순위와 별 증가량, 개발자들의 독립적인 사용 후기, 기술 토론의 깊이, 최근 변경의 실제 영향을 종합해 분야별 순위와 **오늘의 핵심 이슈 TOP 3**를 정합니다. 같은 발표를 여러 곳에 옮긴 글은 한 건으로 봅니다. 커뮤니티 논의가 선정에 결정적이었다면 **지금 주목할 이유**에서 구체적인 근거를 설명하고 **언급된 곳**에 원문을 연결합니다.

**인기 스킬**은 GitHub 순위에 특히 비중을 두고, 다른 근거가 비슷하면 순위가 높은 스킬을 앞에 둡니다. 여러 개발자가 실제 운영 환경에서 같은 문제를 해결했다고 독립적으로 확인하면 차트 밖의 스킬도 첫 번째로 소개할 수 있습니다. 홍보 글 하나의 조회 수에는 큰 비중을 두지 않습니다. 스킬 모음은 한 건으로 집계하고 순위도 모음에만 표시합니다. `GitHub #3`은 브리핑에 실린 순서와 관계없이 전체 언어 일간 차트 3위를 뜻합니다.

전체 브리핑은 분야별 3건씩 최대 12건입니다. 상단의 세 건은 본문에서 뽑아 별도로 집계하지 않습니다. 출처 확인에 제약이 있으면 이를 밝히고 검증한 근거로 판단합니다. 핵심 이슈가 세 건에 못 미치면 이유를 설명합니다. JSON의 `coverage`에는 기존 `github`, `x`, `geeknews`와 함께 `hackernews`, `reddit`의 확인 상태도 담습니다.

The headline-first format draws on Anthropic’s [Morning Note](https://github.com/anthropics/financial-services/blob/main/plugins/vertical-plugins/equity-research/skills/morning-note/SKILL.md). The coverage notes draw on [Market Briefing](https://github.com/itsdanli/market-briefing/blob/main/SKILL.md).

주요 소식을 먼저 보여 주는 구성은 Morning Note를, 누락된 출처를 표시하는 방식은 Market Briefing을 참고했습니다.

## Contributing / 기여하기

Edit the [skill instructions](skills/techbrew/SKILL.md) and rerun `python3 scripts/package.py`. Test duplicate stories and unavailable X posts in a regular chat. Keep both READMEs in sync. Replace any instructions you copied into existing tasks to pick up changes.

[스킬 본문](skills/techbrew/SKILL.md)을 수정한 뒤 `python3 scripts/package.py`를 다시 실행하세요. 일반 채팅에서 같은 발표가 여러 곳에 실린 경우와 X에 접근할 수 없는 경우를 시험해 주세요. 두 README를 함께 수정하고, 기존 예약 작업에 복사한 지침도 새 내용으로 교체하세요.

[MIT License / MIT 라이선스](LICENSE)
