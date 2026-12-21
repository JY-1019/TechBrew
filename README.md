# TechBrew

[English](README.en.md) · [바로 써 보기](#바로-써-보기) · [스킬 원문](skills/techbrew/SKILL.md)

TechBrew는 지난 24시간 동안 GitHub Trending과 개발자 커뮤니티에서 주목받은 AI와 오픈 소스 소식을 **한국어와 영어로** 정리하는 스킬입니다.

## 실행 예시

`$techbrew quick` · 2026-12-17 22:39 KST · 브리핑 일부

**TOP 3** 🏆 [Matt’s Skills](https://github.com/mattpocock/skills) ② [Opensky](https://github.com/saadkamal/opensky) ③ [Gemini](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/)

| 분야 · 반응 | 핵심 변화와 활용 / What it means |
| --- | --- |
| **AI 모델** · [HN 335P](https://news.ycombinator.com/item?id=50925298) | **[Gemini Live Duplex 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/)** · 말하면서도 음성과 영상을 이해합니다. 설명 도중 풀이를 보여 주며 질문할 수 있습니다.<br>*It listens and watches as it speaks. You can show your work and ask a question mid-answer.* |
| **AI 제품** · [HN 551P](https://news.ycombinator.com/item?id=50920909) | **[Opensky 0.9.0](https://github.com/saadkamal/opensky/releases/tag/v0.9.0)** · Mac과 Windows에서 음성 인식을 기본 지원합니다. 설치 직후 말로 앱을 열 수 있습니다.<br>*Voice input is built in on Mac and Windows. You can launch apps by voice right away.* |
| **인기 스킬** · [GitHub #2 · +1,341★](https://github.com/trending?since=daily) | **[Matt Pocock’s Skills](https://github.com/mattpocock/skills)** · Wayfinder가 계획 속 [미정 항목을 되묻습니다](https://github.com/mattpocock/skills/pull/1621). 예를 들어 환불 기준이 정해져야 결제 계획을 마칩니다.<br>*Wayfinder checks for pending decisions. An unresolved refund policy can keep a checkout plan open.* |
| **오픈 소스** · [HN 238P](https://news.ycombinator.com/item?id=50928992) | **[PgBouncer 1.26.2](https://www.pgbouncer.org/changelog.html#pgbouncer-126x)** · 여러 앱이 PostgreSQL 연결을 재사용하도록 돕습니다. [이전 사용자의 권한이 남는지 검사하자는 제안](https://news.ycombinator.com/item?id=50934471)이 나왔습니다.<br>*Apps can reuse PostgreSQL connections. A developer proposed testing for leftover user permissions.* |

[이 브리핑 전체 보기](examples/2026-12-17-quick.md) · [상세 브리핑 예시](examples/2026-12-17.md)

## 바로 써 보기

**ChatGPT · Claude**에서 한 번만 써 보려면 웹 검색을 켜고 [스킬 원문](skills/techbrew/SKILL.md)의 `# TechBrew`부터 끝까지 채팅에 붙여 넣으세요.

**Codex · Claude Code**를 쓴다면 [Node.js 22.20.0 이상](https://github.com/vercel-labs/skills/blob/main/package.json)에서 앱에 맞는 [설치 명령](https://www.skills.sh/docs/cli) 하나만 실행하세요.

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

설치 후 웹 검색이 가능한 채팅에서 원하는 명령을 입력하세요.

| 원하는 결과 | Codex | Claude Code |
| --- | --- | --- |
| 전체 브리핑 · 최대 12건 | `$techbrew` | `/techbrew` |
| 한눈에 · 분야별 1건 | `$techbrew quick` | `/techbrew quick` |
| JSON 내보내기 | `$techbrew JSON` | `/techbrew JSON` |

## 브리핑 읽는 법

- **한눈에** · TOP 3를 한 줄로 보고, 분야별 소식을 표 하나로 비교하세요. 각 소식은 한국어와 영어로 두 문장씩, 무엇이 달라졌고 어디에 쓸 수 있는지 설명합니다. 제목이나 변경 내용을 누르면 원문이 열립니다.
- **전체 브리핑** · TOP 3 표 아래에 소식별로 지금 주목할 이유, 언어별 세 문장의 설명과 활용 예시, 관련 글 최대 2건을 담습니다.

표의 `HN 335P`는 Hacker News에서 받은 335점, `GitHub #2 · +1,341★`는 GitHub 일간 2위와 그날 늘어난 별 1,341개를 뜻합니다.

**주목할 발언**에서는 프로젝트 책임자의 설명이나 개발자 사이에서 논쟁이 된 발언을 원문과 함께 소개합니다. 발언은 전체에서 최대 3건, 한눈에 모드에서 최대 1건이며 소식 수에 포함하지 않습니다.

<details>
<summary>소식 선정 기준과 순위의 의미</summary>

실행 시각부터 24시간을 거슬러 올라가며 기준 시각은 한국 시간(KST)으로 표시합니다.

- [GitHub Trending](https://github.com/trending?since=daily)에서 전체 언어 일간 순위와 당일 늘어난 별 수를 확인합니다. `GitHub #3`은 이 차트의 3위입니다.
- [Hacker News](https://news.ycombinator.com/)와 [GeekNews](https://news.hada.io/)의 주요 글과 댓글, [Reddit](https://www.reddit.com/)의 사용 후기, [X](https://x.com/)의 원문과 후속 토론을 살핍니다. 같은 발표는 한 번만 셉니다.
- 순위와 함께 독립적인 사용 후기, 기술적 쟁점, 변경 사항이 사용자에게 미치는 영향을 따져 본문에서 TOP 3를 고릅니다.
- 인기 스킬은 배포용 `SKILL.md` 등으로 동작을 확인하고 GitHub 순위에 더 큰 비중을 둡니다. 스킬 모음은 한 건으로 셉니다.

근거가 부족하면 해당 분야를 비워 두고, 확인하지 못한 출처와 관심이 늘어난 이유가 불분명한 경우를 표시합니다.

</details>

## 설치와 활용

<details>
<summary>Codex에서 스킬 설치 도구 사용하기</summary>

터미널 명령 대신 Codex 채팅에 아래 요청을 입력해도 됩니다.

```text
$skill-installer install https://github.com/JY-1019/TechBrew/tree/main/skills/techbrew
```

</details>

<details>
<summary>ChatGPT · Claude에 ZIP으로 설치하기</summary>

Python 3.8 이상에서 설치 파일을 만드세요. 외부 패키지는 필요 없습니다.

```sh
git clone https://github.com/JY-1019/TechBrew.git
cd TechBrew
python3 scripts/package.py
```

GitHub의 **Download ZIP**에는 저장소 전체가 들어 있습니다. 설치할 때는 위 명령으로 만든 **`dist/techbrew.zip`**을 올리세요.

- [ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)에서 **Plugins → Skills → Add → Upload from your computer**를 선택하세요.
- [Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)에서 **Plugins → Add → Upload plugin**을 선택하세요. 이전 메뉴에서는 **Customize → Skills → + → Create skill → Upload a skill**을 사용하세요.

설치 후 웹 검색을 켜고 “TechBrew로 오늘의 IT 트렌드 알려 줘”라고 요청하세요.

요금제나 워크스페이스 설정에 따라 업로드 메뉴가 없을 수 있습니다. 이때는 함께 생성된 `dist/techbrew.txt`의 내용을 웹 검색이 가능한 채팅에 붙여 넣으세요.

</details>

<details>
<summary>매일 정해진 시간에 받기</summary>

웹 검색이 가능한 계정에서 반복 작업을 별도로 설정하세요. 별도 서버나 API 키는 필요 없습니다.

1. [ChatGPT](https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt) 웹의 **Scheduled → New task** 또는 [Claude Cowork](https://claude.ai/scheduled-task)의 **Scheduled**에서 작업을 만드세요.
2. [스킬 원문](skills/techbrew/SKILL.md)의 `# TechBrew`부터 끝까지 작업에 붙여 넣으세요. [Claude Cowork에 스킬을 설치했다면](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork) “TechBrew로 오늘의 전체 브리핑을 작성해 줘”라고 입력해도 됩니다.
3. 매일 오전 8시(`Asia/Seoul`)처럼 원하는 시각을 설정하고 저장한 뒤 다음 실행 시각을 확인하세요.

예약 메뉴가 없다면 일반 채팅에서 한 번씩 실행할 수 있습니다. 스킬을 업데이트했다면 작업에 복사한 지침도 교체하세요.

</details>

<details>
<summary>JSON으로 스프레드시트 만들기</summary>

스프레드시트 스킬이 설치되어 있다면 다음처럼 요청해 보세요.

> `$techbrew 한눈에 JSON`을 실행하고 스프레드시트 스킬로 소식마다 한 행씩 정리해 줘. 한영 요약, 선정 이유, 출처와 날짜를 넣고 발언은 별도 시트에 담아 줘.

- `items`는 분야 순서로 정렬됩니다. `top_rank`는 TOP 3의 순번(1~3) 또는 `null`이고, `signal`에는 GitHub 순위 등 관심 지표가 담깁니다.
- `why_now_ko`와 `why_now_en`은 지금 주목할 이유입니다. `mentions`는 관련 글, `remarks`는 브리핑 전체의 발언 목록입니다.
- `items`가 비었다면 `coverage`, `note_ko`, `note_en`에서 출처별 확인 상태와 이유를 확인하세요.

</details>

---

**기여하기** · [스킬 원문](skills/techbrew/SKILL.md)을 변경하면 `python3 scripts/package.py`로 다시 빌드하고, 중복 기사와 X 접근 제한을 처리하는지 확인해 주세요. 두 언어의 README도 함께 갱신해 주세요.

[MIT 라이선스](LICENSE) · 구성 참고 [Morning Note](https://github.com/anthropics/financial-services/blob/main/plugins/vertical-plugins/equity-research/skills/morning-note/SKILL.md) · [Market Briefing](https://github.com/itsdanli/market-briefing/blob/main/SKILL.md)
