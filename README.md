# TechBrew

**한국어** · [English](README.en.md)

GitHub, X, GeekNews에서 지난 24시간 동안 주목받은 기술 소식을 골라 ChatGPT나 Claude 대화에 정리해 주는 오픈 소스 스킬입니다. 분야별로 최대 3개, 하루 최대 12개를 뽑습니다. 각 소식은 원문 링크와 한국어 한 문장, 영어 한 문장으로 읽을 수 있습니다.

> **인기 스킬 / Trending Skills** · 출력 예시
>
> 1. [unslop-anything](https://github.com/erkamyaman/unslop-anything) · [GeekNews 토론](https://news.hada.io/topic?id=38837)
>    - 웹과 모바일 화면에서 반복되는 디자인 패턴과 사용성 문제를 찾아 코드로 고쳐 주는 에이전트 스킬입니다.
>    - This agent skill spots repetitive design patterns and usability issues in web and mobile interfaces and fixes them in code.

[브리핑 전체 예시 보기](examples/2026-12-12.md)

## 매일 받기

웹 검색이 가능한 계정에서 아래 두 방법 중 하나를 선택하세요. 별도 서버나 API 키는 필요 없습니다. **스킬을 설치한 뒤에도 예약은 한 번 설정해야 합니다.** 아래 시각은 예시입니다.

### ChatGPT

1. [SKILL.md](skills/techbrew/SKILL.md)를 열어 `# TechBrew`부터 끝까지 복사하세요. 맨 위의 이름과 설명은 제외합니다.
2. ChatGPT 웹에서 **Scheduled → New task**를 열고 복사한 본문을 작업 지침에 붙여 넣으세요. 프로젝트에 올린 파일은 예약 작업에서 읽을 수 없으므로 본문을 직접 넣습니다.
3. 매일 오전 8시, 시간대 `Asia/Seoul`로 지정하고 저장하세요. Scheduled에서 다음 실행 시각을 확인하고, 알림이 필요하면 **Settings → Notifications**에서 설정하세요.

[ChatGPT 예약 작업 안내](https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt)

### Claude

1. 아래 방법으로 스킬 ZIP을 설치하거나 [SKILL.md](skills/techbrew/SKILL.md)의 `# TechBrew`부터 끝까지 복사하세요.
2. Claude Cowork의 [Scheduled](https://claude.ai/scheduled-task)에서 반복 작업을 만드세요. 설치했다면 아래 문장을, 설치하지 않았다면 복사한 본문을 작업 지침에 넣으세요.

   ```text
   TechBrew 스킬로 오늘의 기술 트렌드를 조사해 네 분야별로 최대 3개씩 한국어와 영어로 원문 링크와 함께 알려줘.
   ```

3. 매일 오전 8시(`Asia/Seoul`)로 저장하고 다음 실행 시각을 확인하세요. 실행 결과는 해당 작업의 Cowork 세션에서 볼 수 있습니다.

[Claude 예약 작업 안내](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork)

## 스킬 설치와 즉시 실행

설치하면 대화할 때마다 본문을 붙여 넣을 필요가 없습니다. ZIP은 저장소 루트에서 Python 3.8 이상으로 만듭니다. 외부 패키지는 필요 없습니다.

```sh
git clone https://github.com/JY-1019/TechBrew.git
cd TechBrew
python3 scripts/package.py
```

- `dist/techbrew.zip`은 설치용입니다. GitHub의 **Download ZIP**은 저장소 전체를 담으므로 업로드용으로 쓰지 마세요.
- `dist/techbrew.txt`는 예약 작업이나 일반 채팅에 붙여 넣는 본문입니다. ZIP과 같은 지침을 사용합니다.

| 서비스 | ZIP 설치 경로 |
| --- | --- |
| [ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) | Plugins → Skills → Add → Upload from your computer |
| [Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) | Plugins → Add → Upload plugin 또는 Customize → Skills → + → Create skill → Upload a skill |

설치 후 웹 검색을 켜고 “TechBrew로 오늘의 IT 트렌드 알려줘”라고 요청하세요. 요금제나 관리자 설정에 따라 메뉴가 다를 수 있습니다. 예약 메뉴가 없다면 일반 채팅에 지침 본문을 붙여 넣어 한 번 실행할 수 있습니다.

## 무엇을 고르나요?

| 분야 | 선정 대상 |
| --- | --- |
| AI 제품 | 실제로 쓸 수 있는 앱, 서비스, 새 기능 |
| 인기 스킬 | `SKILL.md` 등으로 설치 방법과 동작을 확인할 수 있는 에이전트 스킬과 모음 |
| AI 모델 | 새 모델, 공개 가중치, 성능 평가와 기능 변화 |
| 오픈 소스 | 라이브러리, 개발 도구, 인프라, 커뮤니티의 주요 변화 |

기본 범위는 실행 시각부터 거슬러 24시간이며, 한국 시각으로 표시합니다. 다음 근거를 바탕으로 각 분야의 순위를 정합니다.

- [GitHub Trending](https://github.com/trending?since=daily)에서 당일 순위와 하루 동안 늘어난 별 수를 살핍니다.
- [X](https://x.com/)에서 원 게시물의 반응과 독립적인 후속 논의를 확인합니다.
- [GeekNews](https://news.hada.io/)에서 순위, 포인트, 댓글을 살핍니다. [공식 피드](https://news.hada.io/rss/news)는 게시 시각과 토론 링크를 찾는 데 씁니다.

출처별로 반응을 비교하고 여러 곳에서 독립적으로 주목받은 소식을 우선합니다. 같은 사건은 한 분야에만 넣습니다. 조회할 수 없었던 출처를 표시하며, 검증된 소식이 부족하면 3개보다 적게 싣습니다. 실시간 확인이 전혀 불가능하면 그 사실만 알립니다.

## 기여하기

[스킬 본문](skills/techbrew/SKILL.md)을 수정한 뒤 `python3 scripts/package.py`를 다시 실행하세요. 일반 채팅에서 먼저 시험하고, 같은 발표가 두 곳에 실린 경우와 X에 접근할 수 없는 경우도 확인해 주세요. 두 언어의 README에 변경 사항을 반영하세요. 기존 예약 작업에 본문을 복사했다면 새 내용으로 교체해야 합니다.

[MIT 라이선스](LICENSE)
