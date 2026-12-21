# TechBrew

[English](README.en.md) · [바로 써 보기](#바로-써-보기) · [스킬 원문](skills/techbrew/SKILL.md)

TechBrew는 지난 24시간 동안 GitHub Trending과 개발자 커뮤니티에서 주목받은 AI와 오픈 소스 소식을 **한국어와 영어로** 정리하는 스킬입니다.

## 실행 예시

`$techbrew quick` · 2026-12-21 · 11:25 KST · 지난 24시간 · 소식 4건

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

[발언과 출처 확인 범위까지 보기](examples/2026-12-21-quick.md) · [전체 모드 예시](examples/2026-12-17.md)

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

TOP 3에서는 각 소식의 제목 아래에 무엇이 달라졌고 누구에게 유용한지 한국어와 영어로 설명합니다. 설명 아래에서 GitHub 순위나 커뮤니티 반응과 원문 링크를 확인할 수 있습니다.

- **한눈에** · TOP 3를 언어별 두 문장씩 소개합니다. 아래 표에는 분야별로 한 건씩 담고, 앞에서 소개한 소식에는 활용 팁이나 주의점을 덧붙입니다.
- **전체 브리핑** · TOP 3를 언어별 세 문장씩 소개하고 각각의 선정 이유를 밝힙니다. 분야별 본문에는 활용 사례와 소식당 최대 두 건의 관련 글을 담습니다.

`HN 549P`는 Hacker News에서 받은 549점, `GitHub #1 · +1,240★`는 GitHub 일간 1위와 그날 늘어난 별 1,240개를 뜻합니다. 수치는 브리핑 작성 시점 기준입니다.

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
