<div align="center">

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/header-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/header-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img alt="Susan, AI Engineer, Backend Developer. 필요한 것부터 직접 만들어 쓰고 운영하며 부딪힌 문제를 고쳐 왔습니다. 지금 운영 중인 서비스: 다온뱅크, stock-bot, Interface Hub, Latent, budgetBook, 고양이 수유 리포트, 빌라 경매 모의입찰, 에이전트 레시피, 냉장고 재료 레시피 도우미" src="assets/header-light.svg" width="100%">
</picture>

<a href="https://park1217.github.io"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/btn-portfolio-dark.svg">
  <img alt="포트폴리오 사이트" src="assets/btn-portfolio-light.svg" height="36">
</picture></a>
<a href="mailto:fasosan@gmail.com"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/btn-email-dark.svg">
  <img alt="이메일 fasosan@gmail.com" src="assets/btn-email-light.svg" height="36">
</picture></a>

</div>

<br />

## About

3년 넘게 금융·헬스케어 도메인에서 백엔드를 만들었습니다. 대출 한 건의 등록부터 해제까지, 외부기관 API 연동, AWS에서 Azure로 서버 이전처럼 정확성이 중요한 업무를 주로 맡았어요.

요즘은 그 위에 AI를 얹고 있습니다. RAG·LLM·에이전트를 쓴 서비스 아홉 개를 직접 만들어 배포하고 운영하고 있습니다.

가장 좋아하는 건 새로운 걸 도전하고, 연구하고, 직접 만들어가는 거예요.

<br />

## Tech Stack

<p align="center">
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/tech-stack-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/tech-stack-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/tech-stack-dark.svg">
  <img alt="기술 스택 — AI·LLM: LangChain, LangGraph, RAG, LLM APIs, pgvector, FAISS / ML: FinBERT, XGBoost, scikit-learn / Backend: FastAPI, Node.js, Spring / Languages: Python, TypeScript, Java, JavaScript / Data: PostgreSQL, Oracle, MySQL, Redis / Frontend: React, Next.js, Vue.js, Tailwind / Infra: Docker, Jenkins, Kafka, AWS, Azure, Linux" src="assets/tech-stack-light.svg" width="100%">
</picture>
</p>

<br />

## Projects

AI가 들어간 서비스 중 여섯 곳은 **안내 에이전트가 요청을 받아 기능 에이전트에게 나눠 맡기는 구조**(LangGraph·LangChain)이고, budgetBook은 코치 에이전트 하나가 도구를 고르며, 빌라 경매·에이전트 레시피는 에이전트 없이 AI를 한 번씩만 부릅니다. 돈·주문·알림처럼 되돌리기 어려운 일은 에이전트 도구에서 빼고 사람이 승인하거나 정해진 코드가 하게 했어요. 요청 한 건마다 어떤 에이전트가 어떤 순서로 일했는지는 각 서비스의 백오피스 실행 기록에서 봅니다.

| 서비스 | 대표 결과 · 바로가기 |
|:--|:--|
| 🏦 **다온뱅크**<br />이체·대출·상담 챗봇을 갖춘 은행 서비스 | 관리자 챗봇 서버 오류 **11건 → 0건**<br />[데모](https://daon.chozip.com) · [코드](https://github.com/PARK1217/bank-portfolio) |
| 📈 **stock-bot**<br />증권사 세 계좌 통합 조회와 매매 직접 승인 | 맞는 담당 에이전트로 보낸 질문 **10개 → 15개**(15개 중)<br />[데모](https://stock.chozip.com/demo) |
| 🛰️ **Interface Hub**<br />외부 인터페이스 관제와 장애 원인 분석 | 운영 AI 분석(최근 7일) **LLM 답 0건 → 정상 답**<br />[데모](https://interface-hub.chozip.com/) · [코드](https://github.com/PARK1217/interface-hub) |
| 🧭 **Latent**<br />AI 소식을 일과 공부에 맞춰 정리하는 브리핑 | 흐름 질문 답 시간 **104초 → 13.8초**<br />[데모](https://latent.chozip.com/demo) · [서비스](https://latent.chozip.com) |
| 💸 **budgetBook**<br />지출을 분석해 아낄 곳을 알려주는 가계 코치 | 금액은 모두 도구가 계산하고 답 속 금액을 검증 노드가 대조<br />[데모](https://budget.chozip.com/demo) |
| 🐱 **고양이 수유 리포트**<br />수유·체중 기록과 위험 신호 알림 | 자동 테스트 **52개 → 90개**<br />[데모](https://cat.chozip.com/demo) |
| 🏠 **빌라 경매 모의입찰**<br />경매 물건을 모아 수익을 계산하고 모의입찰 기록 | 수도권 법원 16곳 물건을 매일 모아 계산<br />[데모](https://auction.chozip.com/demo) · [서비스](https://auction.chozip.com) |
| 🧑‍🍳 **에이전트 레시피**<br />에이전트 서비스를 만들 프롬프트 빌더 | 기준 프롬프트와 **177줄 중 177줄** 일치<br />[데모](https://prompt.chozip.com/demo) · [서비스](https://prompt.chozip.com) |
| 🍳 **냉장고 재료 레시피 도우미**<br />남은 재료로 쉬운 한 끼 레시피 추천 | 같은 요리 레시피 다시 열기 **31초 → 0.1초**<br />[서비스](https://easycook.chozip.com) |

<sub>구성도 색: 🟩 에이전트(LLM) · ⬜ 정해진 코드 · 🟧 사람</sub>

<br />

### 🏦 다온뱅크 (Da-On Bank)

<sub>라이브 데모 운영 중</sub><br />
고객 질문에는 근거가 있을 때만 답하고, 돈이 움직이는 일은 에이전트 손에 닿지 않게 한 은행 서비스입니다. 이체(같은 은행·타행·거액)부터 자동이체, 대출 한도조회→신청→약정→실행→상환, 상담 챗봇, 이상거래 탐지, 관리자 콘솔까지 실제 은행 업무 흐름을 따라갑니다.

**[데모 사이트 →](https://daon.chozip.com)** &nbsp;·&nbsp; **[저장소 →](https://github.com/PARK1217/bank-portfolio)**

`FastAPI` `Next.js 14` `PostgreSQL(pgvector)` `Kafka` `LangGraph` `LangChain` `XGBoost` `IsolationForest` `Phoenix`

```mermaid
flowchart LR
  Q([고객 질문]) --> G[앞단 가드<br/>권한·범위 확인]:::code
  G --> R{{안내 에이전트<br/>규칙 먼저}}:::ai
  R --> A[약관·FAQ 상담 RAG]:::ai
  R --> P[상품 추천]:::code
  R --> I[사기·사고 신고]:::code
  R --> C[되묻기]:::code
  A & P & I & C --> F[마무리 · 실행 기록]:::code
  F -.->|비동기| V[답변 평가]:::ai
  D[FAQ 초안]:::ai --> H[FAQ 승인]:::hu
  classDef ai fill:#DDEFEA,stroke:#14806E,color:#1B2330
  classDef code fill:#FFFFFF,stroke:#4F5B6A,stroke-dasharray:4 3,color:#1B2330
  classDef hu fill:#F6EAD0,stroke:#B47A00,color:#1B2330
```

| 에이전트가 하는 일 | 사람이 승인하거나 정해진 코드가 하는 일 |
|---|---|
| 약관·FAQ 안내, 상품 목록·사고 신고 안내, 이상거래 사유 설명, FAQ 초안, 답변 채점 (도구는 모두 읽기 전용) | 이체·정산·자동이체, 대출 심사(XGBoost, 0.30~0.85는 직원 검토 큐)·실행, 이상거래 규칙과 점수, 계좌 상태 변경, FAQ 승인, 알림 — 에이전트 도구 목록에 없음 |

- **자동 테스트 — 16개 실패 → 131개 통과**<br />원래: 25개 중 16개가 오래된 기대값으로 실패한 채라 고쳐도 확인 불가<br />바꾼 것: 기대값을 바로잡고 질문 분류·도구 안전·실행 기록·실제 DB 테스트를 더해 자동으로 돌게 함
- **관리자 챗봇 서버 오류 — 같은 질문 131개 × 3번에서 11건 → 0건**<br />원래: LLM이 실패하면 대신 답을 만드는 코드가 빈 값을 읽다 멈춰 500 오류<br />바꾼 것: 실패하면 관련 약관 제목으로 안내하게 고치고 회귀 테스트 추가

> 더 고민하는 것 — 대체 모델(Mistral·HuggingFace)이 막혀 있어 1순위 모델이 멈추면 답이 끊길 수 있음. 대체 순서를 다시 정하고 같은 조건에서 LLM 응답 시간을 다시 잴 예정.

---

### 📈 주식 자동매매 비서 (stock-bot)

<sub>집 로컬 서버 24시간 상주 · 실계좌 연동</sub><br />
증권사 세 계좌(토스 미국, 한국투자 ISA·연금)를 한 대시보드로 보고, 분석과 설명은 에이전트가 하되 매매 결정은 사람이 하는 반자동 투자 비서입니다. 예측은 7·14·21영업일 뒤 실제 가격으로 스스로 채점하고(8,938건, 방향 46% · 범위 83%), 실계좌 자동매매는 기본으로 잠겨 있습니다.

**[라이브 데모 → stock.chozip.com/demo](https://stock.chozip.com/demo)** &nbsp;·&nbsp; 저장소 비공개<br />
데모는 합성 데이터만 보여줍니다 — 실계좌·자산과 완전히 격리됩니다. 직접 로그인 비밀번호: `demo`

`Python` `FastAPI` `PostgreSQL` `Redis` `APScheduler` `LangGraph` `LangChain` `Claude·OpenAI` `FinBERT` `Docker`

```mermaid
flowchart LR
  Q([질문 · 실계좌 또는 데모]) --> G[앞단 가드<br/>데모 상한·캐시]:::code
  G --> R{{안내 에이전트<br/>규칙 먼저}}:::ai
  R --> S[종목 리서치]:::ai
  R --> P[포트폴리오 분석]:::ai
  R --> M[시장·거시]:::ai
  R --> T[용어 풀이]:::ai
  R --> I[ISA·리밸런싱 안내]:::ai
  R --> C[되묻기]:::code
  S & P & M & T & I & C --> F[마무리 · 실행 기록]:::code
  H[제안 승인]:::hu --> O[주문]:::code
  classDef ai fill:#DDEFEA,stroke:#14806E,color:#1B2330
  classDef code fill:#FFFFFF,stroke:#4F5B6A,stroke-dasharray:4 3,color:#1B2330
  classDef hu fill:#F6EAD0,stroke:#B47A00,color:#1B2330
```

| 에이전트가 하는 일 | 사람이 승인하거나 정해진 코드가 하는 일 |
|---|---|
| 종목·포트폴리오·시장 분석, 용어 풀이, ISA 상태와 승인 대기 제안 설명 (모두 읽기만, "승인은 대시보드 버튼에서") | 주문, ISA 승인·취소·킬스위치, 리스크 규칙, 예측 채점, 스케줄러, 알림 — 에이전트 도구 목록에 없음. 데모는 합성 데이터만 쓰고 실계좌·주문 함수에 닿지 않음 |

- **맞는 담당 에이전트로 보낸 질문(대표 질문 15개) — 10개 → 15개**<br />원래: 키워드 분기라 금리·용어·ISA를 구분 못 하고 'ISA'를 미국 종목 코드로 오인<br />바꾼 것: 시장·거시·용어 풀이·ISA 안내 담당을 따로 두고 ISA·IRP를 종목 코드 후보에서 뺌
- **자동 테스트 — 0개 → 139개**<br />원래: 하나도 없어 주문 경로나 기존 답을 건드렸는지 확인 불가<br />바꾼 것: 기존 프롬프트 글자 단위 동일, 데모와 실계좌 분리, 주문 기능이 도구에 없는지 테스트
- **AI 모델 — 실제 호출에서 자료가 없으면 "모르겠다"고 답하고 미덥지 않은 출처는 답에 넣지 않음**<br />원래: 무료 Groq의 하루 토큰 한도 때문에 뉴스 요약을 가벼운 모델·캐시·묶음 처리로 우회<br />바꾼 것: Claude·OpenAI로 옮기고 작업마다 모델을 설정 화면에서 고르게 함

> 더 고민하는 것 — 지금 전후 비교는 질문이 어디로 가는지만 잰 것이라 같은 질문을 무료·유료 모델에 넣어 답 품질을 직접 비교하려고 함. 차트 판독은 적중률이 쌓인 뒤 자동매매에 쓸지 정함.

---

### 🛰️ Interface Hub

<sub>라이브 데모 운영 중</sub><br />
REST·SOAP·MQ·SFTP·Batch 같은 외부 인터페이스를 한 화면에서 등록·실행·감시·재처리하는 관제 플랫폼으로, 장애 원인은 에이전트가 근거를 모아 가설과 점검 순서로 제안합니다. LLM 키가 없어도 표·템플릿·근거 요약으로 답이 이어집니다.

**[라이브 →](https://interface-hub.chozip.com/)** &nbsp;·&nbsp; **[저장소 →](https://github.com/PARK1217/interface-hub)**

`FastAPI` `Vue 3` `PostgreSQL` `Redis` `WebSocket` `LangGraph` `LangChain` `scikit-learn` `GitHub Actions`

```mermaid
flowchart LR
  Q([AI 질문 · 장애 화면 버튼]) --> G[앞단 가드<br/>캐시·실패 재사용]:::code
  G --> R{{안내 에이전트<br/>키워드 규칙}}:::ai
  R --> S[통계 분석]:::ai
  R --> C[설정 점검]:::ai
  R --> K[장애 사례 검색]:::ai
  R --> A[장애 원인 분석]:::ai
  A -->|대상 불명| Q2[되묻기]:::code
  S & C & K & A & Q2 --> F[마무리 · 실행 기록]:::code
  D[장애 감지·묶기]:::code --> H[재처리·해결 처리]:::hu
  classDef ai fill:#DDEFEA,stroke:#14806E,color:#1B2330
  classDef code fill:#FFFFFF,stroke:#4F5B6A,stroke-dasharray:4 3,color:#1B2330
  classDef hu fill:#F6EAD0,stroke:#B47A00,color:#1B2330
```

| 에이전트가 하는 일 | 사람이 승인하거나 정해진 코드가 하는 일 |
|---|---|
| 운영 통계·설정 설명, 과거 장애 사례 요약, 원인 가설과 점검 순서 제안 (읽기 전용 세션) | 인터페이스 실행·재처리, 장애 해결 처리, 음소거, 시크릿 조회, 알림 — 에이전트 도구 목록에 없음. 장애 감지·SLA·이상 탐지는 정해진 코드 |

- **자동 테스트 — 3개 → 44개**<br />원래: 3개뿐이라 AI 분석 경로를 바꾸면 무엇이 깨지는지 알 수 없음<br />바꾼 것: 질문 분류·에이전트별 답·위험한 도구 차단·실행 기록 권한 테스트
- **GitHub 자동 검사(CI) — 40번 연속 실패 → 통과**<br />원래: 설정 파일 오류로 40번 연속 시작도 못 하고 코드 검사 경고 154건<br />바꾼 것: 설정 파일과 경고를 고치고 검사용 비밀값을 GitHub Secret으로 옮김
- **운영 AI 분석(최근 7일) — LLM 0건 → 근거를 바탕으로 원인 가설·점검 순서를 답함**<br />원래: Mistral 호출 실패·HuggingFace 연결 실패로 LLM 답 0건, 근거 요약만 나감<br />바꾼 것: 막힌 Mistral 대신 OpenAI 모델(gpt-6-luna)을 먼저 부르게 함

> 더 고민하는 것 — 원인 분석은 지금 장애 화면의 버튼으로만 돎. 장애가 열리자마자 자동으로 돌릴지는 비용과 함께 고민 중이고 같은 장애로 모델별 답 품질도 비교하려고 함.

---

### 🧭 Latent · AI 흐름 브리핑

<sub>운영 중 · 에이전트 10개 · 공개 데모</sub><br />
AI 소식과 논문을 번역해 모아 두고 "그래서 나는 무엇을 하면 되나"를 일·이직·창업·공부 용도별로 알려 주는 브리핑 서비스입니다. 흐름 숫자·예측·원문 점검은 AI 없이 코드에 맡기고(0원), 에이전트는 그 숫자를 근거로 씁니다.

**[라이브 데모 → latent.chozip.com/demo](https://latent.chozip.com/demo)** &nbsp;·&nbsp; **[서비스 →](https://latent.chozip.com)** &nbsp;·&nbsp; 저장소 비공개<br />
가입 없이 데모 회원으로 회원 기능을 써 볼 수 있습니다. 질문 기록이 예시로 5개 들어 있고 질문은 하루 5번까지입니다. 매일 새벽 4시 40분에 처음 상태로 돌아갑니다.

`Python` `FastAPI` `LangGraph` `PostgreSQL` `Redis` `FAISS·BM25` `XGBoost` `OpenAI`

```mermaid
flowchart LR
  Q([질문]) --> R{{안내 에이전트<br/>규칙 먼저}}:::ai --> QA[질의응답<br/>찾기→고르기→답+출처]:::ai
  S([매일·매주 일정]) --> C[논문 수집]:::ai --> T[번역]:::ai --> A[주제 흐름 분석]:::ai --> W[보고서 작성]:::ai --> H[승인 뒤 메일]:::hu
  S --> X[흐름 조사 · 용도별 브리핑 · 추천 질문 · 검증]:::ai
  classDef ai fill:#DDEFEA,stroke:#14806E,color:#1B2330
  classDef hu fill:#F6EAD0,stroke:#B47A00,color:#1B2330
```

- 에이전트: 고르기·요약·번역·흐름 분석·보고서·브리핑, 출처를 단 답변, 표본 AI 채점
- 사람·코드: 흐름 숫자와 예측, 링크·날짜·출처 기계 점검, 아침 요약 보고서는 사람이 승인한 뒤에만 메일 발송

- **흐름 질문 답 시간(같은 질문 8개) — 104초 → 13.8초**<br />원래: '요즘 뜨는 AI 주제는?'을 안내 AI가 보고서 요청으로 잘못 보내 104초 뒤 질문과 맞지 않는 답<br />바꾼 것: 안내를 규칙 먼저로, AI는 애매할 때만
- **흐름·진로 질문 답의 도움 점수(5점 만점, 8개) — 3.1 → 5.0, 8번 모두 더 나음**<br />원래: 기사만 근거로 써서 '판단할 수 없습니다'라고만 답함<br />바꾼 것: 흐름 숫자·예측·사용 보고서를 답의 근거로 함께 넣음
- **원문을 확인하지 못한 사건 — 44건 → 1건**<br />원래: PDF를 못 읽고 일부 사이트가 접속을 막아 44건 미확인<br />바꾼 것: PDF 읽기를 붙이고 같은 소식의 다른 출처로 대조

> 더 고민하는 것 — 방향 예측은 첫 실제 채점이 2027년 1월이라 그때 맞는지 보고 예측 방식을 다시 정함.

---

### 💸 budgetBook · AI 가계 코치

<sub>운영 중 · 공개 데모</sub><br />
뱅크샐러드 내보내기 파일 하나를 올리면 지출 흐름을 읽어 새는 돈을 지키고 늘어난 소비를 아끼며 자산을 늘리는 방법을 숫자로 코칭하는 개인 재무 웹앱입니다. LLM은 도구를 고르고 문장만 쓰며 금액 계산은 모두 도구가 맡습니다. 숫자 검증 노드가 답 속 금액을 도구 결과와 대조합니다.

**[라이브 데모 → budget.chozip.com/demo](https://budget.chozip.com/demo)** &nbsp;·&nbsp; 저장소 비공개<br />
가입 없이 가상 인물 '김데모'의 12개월치 합성 데이터로 둘러볼 수 있고 매일 새벽 4시에 처음 상태로 돌아갑니다.

`Python` `FastAPI` `Next.js` `PostgreSQL(pgvector)` `LangGraph` `LiteLLM` `Claude·OpenAI` `Docker`

```mermaid
flowchart LR
  Q([질문 · 코치 탭]) --> A{{코치 에이전트<br/>도구 고르기}}:::ai
  A -->|최대 4번| T[도구 11종<br/>지출 집계·거래 검색·대출 계산·금리]:::code
  T --> A
  A --> V[숫자 검증<br/>도구 결과와 대조]:::code
  V -->|없는 숫자면 1번 다시| A
  V --> R([답 · 2~5문장])
  C[확인 카드<br/>상환 방식·금리 유형]:::hu --> K[계산에 반영]:::code
  classDef ai fill:#DDEFEA,stroke:#14806E,color:#1B2330
  classDef code fill:#FFFFFF,stroke:#4F5B6A,stroke-dasharray:4 3,color:#1B2330
  classDef hu fill:#F6EAD0,stroke:#B47A00,color:#1B2330
```

- 에이전트: 질문에 맞는 도구 고르기, 도구가 낸 숫자로 2~5문장짜리 답 쓰기, AI 연간 진단 리포트 서술
- 사람·코드: 지출 분류와 소비·자산 형성 구분, 대출 원리금 분리, 상환과 갈아타기 계산은 코드가 하며 데이터만으로는 알 수 없는 조건(상환 방식, 금리 유형, 출생연월)은 사람이 확인 카드로 답함. 가계 격리와 인증, 업로드 원본 즉시 삭제도 코드가 지킴

---

### 🐱 고양이 수유 리포트

<sub>집 로컬 서버 · 가족이 사용 중</sub><br />
수유를 처음 해 보는 집사가 젖먹이 고양이의 위험 신호를 놓치지 않도록 만든 가족용 앱입니다. 계산과 알림은 코드에 맡기고 AI는 이유와 돌봄 안내만 합니다.

**[라이브 데모 → cat.chozip.com/demo](https://cat.chozip.com/demo)** &nbsp;·&nbsp; 저장소 비공개<br />
데모는 합성 데이터의 '데모냥이'만 보여줍니다 — 실제 사용자·아이 정보와 격리되고 나가면 초기화됩니다.

`React` `TypeScript` `Express` `PostgreSQL(pgvector)` `LangGraph` `LangChain` `OpenAI·Claude` `Web Push` `Jenkins`

```mermaid
flowchart LR
  Q([AI 요청]) --> G[앞단 가드<br/>로그인·멤버 확인]:::code --> K[시맨틱 캐시<br/>챗봇만]:::code --> R{{안내 에이전트}}:::ai
  R --> A1[기록 요약]:::ai
  R --> A2[돌봄 가이드 상담]:::ai
  R --> A3[사진 관찰]:::ai
  R --> A4[이상 신호 설명]:::ai
  A1 & A2 & A3 & A4 --> F[마무리 · 실행 기록]:::code
  classDef ai fill:#DDEFEA,stroke:#14806E,color:#1B2330
  classDef code fill:#FFFFFF,stroke:#4F5B6A,stroke-dasharray:4 3,color:#1B2330
```

- 에이전트: 오늘 기록 요약, 출처를 단 돌봄 답변, 사진 관찰(진단 안 함), 이상 신호의 이유 설명
- 정해진 코드: 급여량·성장 계산, 공복 위험·배변·소변 판정, 기록 저장, 수유 알림 발송(Web Push)

- **자동 테스트 — 52개 → 90개**<br />원래: AI 경로를 확인하는 테스트가 없음<br />바꾼 것: 에이전트별 동작, 옛 키 없이 동작, 도구 DB 쓰기 차단 테스트

> 더 고민하는 것 — 실제로 써 보니 이유식 전환기나 사료로 바꾼 뒤에 위험 경고가 잘못 뜨는 일이 있어 그때마다 기준을 고쳤습니다. 고양이마다 자라는 속도가 달라 경고 기준을 어디까지 맞춰 줄지 계속 보는 중입니다.

---

<table>
<tr>
<td width="50%" valign="top">

### 🏠 빌라 경매 모의입찰

수도권 법원 16곳의 빌라·아파트 경매 물건을 매일 모아 수익을 계산하고, 돈을 걸지 않고 모의입찰로 판단을 연습하는 개인용 웹앱입니다.

**[라이브 데모 →](https://auction.chozip.com/demo)** · **[서비스 →](https://auction.chozip.com)** · 저장소 비공개<br />
단추 하나로 데모 계정에 들어가면 물건 목록부터 보입니다. 데모에서 저장한 기록과 관심 물건은 하루가 지나면 지워집니다.

`FastAPI` `PostgreSQL` `JavaScript` `OpenAI` `Jenkins`

이 서비스 자체는 에이전트 없이 코드로 돌아갑니다. AI(OpenAI)는 권리 한 줄 요약과 초보 해설, 도우미 답, 분석 해설을 쓸 때 **한 번씩만** 부르고, 수집·수익·세금 계산·안정성 판정은 코드로 처리하고 입찰 판단은 사람이 내립니다.

</td>
<td width="50%" valign="top">

### 🧑‍🍳 에이전트 레시피

여러 에이전트가 함께 일하는 서비스를 Claude Code에 맡길 프롬프트를 8단계로 골라 가며 만드는 빌더입니다.

**[라이브 데모 →](https://prompt.chozip.com/demo)** · **[서비스 →](https://prompt.chozip.com)** · 저장소 비공개<br />
방문자마다 가입이나 동의 없이 임시 계정이 생기고 24시간 뒤 지워집니다. 예시 케이스 3개가 들어 있고 그중 하나에 기준으로 삼은 177줄 프롬프트가 담겨 있습니다.

`FastAPI` `PostgreSQL` `JavaScript` `OpenAI` `Jenkins`

AI 도우미 5가지(메모 가져오기·설명 다듬기·구성 추천·기술 추천·프롬프트 점검)는 **제안만** 하고 「적용」은 사람이 누릅니다. 기획할 때 어떤 구조로 갈지 틀을 잡고 에이전트 프롬프트를 쉽게 쓸 틀을 만들어 보고 싶어 시작했습니다. 같은 값을 고르면 기준으로 삼은 177줄짜리 프롬프트와 **177줄 모두 같게** 나오는지 배포 전마다 자동으로 대조합니다.

</td>
</tr>
</table>

### 🍳 냉장고 재료 레시피 도우미

집에 남은 재료로 한 끼를 해 먹고 싶은 1인 가구와 요리 초보를 위한 웹앱입니다. 재료를 적거나 냉장고 사진을 올리면 따라 하기 쉬운 요리를 골라 출처를 붙인 레시피로 보여 줍니다.

**[서비스 →](https://easycook.chozip.com)** · 저장소 비공개<br />
로그인 없이 쓸 수 있고, 냉장고 기록은 브라우저마다 따로 저장됩니다.

`FastAPI` `LangGraph` `PostgreSQL(pgvector)` `JavaScript` `OpenAI` `Claude` `Jenkins`

AI 에이전트 넷(안내·요리 고르기·레시피 풀이·검토)이 모아 둔 자료에서만 근거를 찾아 출처를 붙이고, 근거가 없으면 찾지 못했다고 답합니다. 사진 인식은 싼 모델로 한 번만 보고 헷갈리는 재료는 사람에게 묻습니다. 사람이 고친 재료 이름은 그 집에는 바로 반영하고, 다른 집 두 곳 이상이 똑같이 고쳤을 때만 모두에게 반영합니다. 검토를 통과한 레시피는 창고에 쌓아 둡니다. 같은 요리를 다시 열면 AI를 부르지 않고 **31초 → 0.1초**에 보여 줍니다.

<br />

## Contact

<div align="center">

궁금한 점이나 협업 제안은 언제든 편하게 연락 주세요.

**[fasosan@gmail.com](mailto:fasosan@gmail.com)** &nbsp;·&nbsp; **[github.com/PARK1217](https://github.com/PARK1217)**

</div>
