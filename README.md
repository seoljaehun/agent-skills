<div align="center">

# Skills

**프로젝트의 시작부터 완성까지, AI와 함께하는 체계적인 워크플로.**

아이디어를 설계로, 설계를 실행으로 연결하는 재사용 가능한 Agent Skills 모음입니다.

![Agent Skills](https://img.shields.io/badge/Agent_Skills-24292f?style=flat-square)
![Documentation](https://img.shields.io/badge/Documentation-0d9488?style=flat-square)
![Spec--Driven Development](https://img.shields.io/badge/Spec--Driven_Development-6366f1?style=flat-square)

[Skills](#skill-catalog) · [Installation](#installation) · [Workflow](#workflow) · [한국어 스킬 번역본](./translation_Ko/)

</div>

---

<a name="skill-catalog"></a>

## 🧩 Skills

| Skill | Description | Source |
| :--- | :--- | :---: |
| **[DocFlow](#docflow)** | 프로젝트·연구 설계를 오래 유지할 수 있는 문서로 관리 | [SKILL.md](./docflow/SKILL.md) |
| **[Spec Run](#spec-run)** | Spec Kit의 명세·설계·구현·검증 절차를 체계적으로 실행 | [SKILL.md](./spec-run/SKILL.md) |

<a name="installation"></a>

## 📦 Installation

[Skills CLI](https://github.com/vercel-labs/skills)를 이용해 프로젝트에서 필요한 스킬을 설치합니다.

```bash
# DocFlow
npx skills add https://github.com/seoljaehun/Skills/tree/main/docflow

# Spec Run
npx skills add https://github.com/seoljaehun/Skills/tree/main/spec-run
```

Node.js가 설치된 환경에서 설치할 에이전트를 선택하세요. 모든 프로젝트에서 사용하려면 설치 명령에 `-g`를 추가합니다. 한국어 번역본은 [`translation_Ko/`](./translation_Ko/)에서 확인할 수 있습니다. 동일한 스킬의 영문·한국어 버전을 중복 설치할 필요는 없습니다.

---

<a name="docflow"></a>

## 📝 DocFlow

`Project & Research Documentation`

대화, 아이디어, 결정 사항을 프로젝트가 끝날 때까지 유지할 수 있는 Markdown 문서로 정리합니다. 프로젝트 전체 설계와 개별 기능의 세부 설계를 분리하며, 기존 문서의 갱신과 검토까지 지원합니다.

**Highlights**

- 프로젝트 요구사항·아키텍처·결정·로드맵을 체계적으로 관리
- 연구 질문·가설·실험 설계·평가 기준을 사전에 정의
- 사용자 승인, 단일 정본 관리, 문서 일관성 검토
- 기능 또는 실험 착수 문서를 통해 다음 작업으로 인계

### Usage

DocFlow를 선택한 뒤, 다음과 같이 자연어로 요청합니다.

| 요청문 | 동작 |
| :--- | :--- |
| `프로젝트 문서 작성` | 프로젝트 전체 설계 문서 작성 |
| `연구 문서 작성` | 연구·실험 설계 문서 작성 |
| `문서 갱신: <변경 사항>` | 기존 문서를 필요한 범위만 수정 |
| `문서 검토` | 누락·중복·충돌 검토 및 판정 |
| `기능 문서 작성: <기능>` | 외부 기능 명세 도구를 사용하지 않을 때 기능 상세 문서 작성 |
| `착수 문서 작성: <기능 또는 실험>` | 개발·실험 시작에 필요한 인계 자료 작성 |

### Outputs

```text
docs/                            # 프로젝트 설계
├── project-overview.md
├── requirements.md
├── architecture.md
├── decisions.md
├── roadmap.md
└── features/                   # 외부 기능 명세 도구를 사용하지 않을 때
study/                           # 연구 설계
├── research-overview.md
├── experiment-design.md
└── evaluation.md
kickoff/                         # 기능·실험 착수 자료
└── <feature-slug>.md
```

프로젝트의 범위에 맞춰 필요한 문서만 생성하며, 코드 구현과 실제 실험 수행·결과 분석은 포함하지 않습니다.

[📖 Skill reference](./docflow/SKILL.md) · [Document guide](./docflow/references/doc-guide.md)

---

<a name="spec-run"></a>

## ⚙️ Spec Run

`Structured Spec-Driven Development`

DocFlow의 프로젝트 설계를 바탕으로 [Spec Kit](https://github.com/github/spec-kit)의 기능 명세, 설계, 구현 및 검증 과정을 짧은 자연어 요청으로 실행합니다. Spec Kit을 대체하지 않고 실행 순서와 범위, 승인 관문, 세션 간 인계를 관리합니다.

**Highlights**

- Run A/B/C를 통한 단계별 실행 및 작업 범위 제어
- 프로젝트 설계와 기능 명세 간 일관성 유지 및 변경 영향 분석
- 미결정 사항과 충돌 발생 시 중단하고 사용자 확인
- `progress.md` 체크포인트를 통한 세션·에이전트 간 작업 인계

### Usage

> [!IMPORTANT]
> 프로젝트 폴더를 연 CLI 에이전트에서 사용합니다. 프로젝트에 설치된 Spec Kit 명령과 `docs/project-overview.md`가 필요하며, 실행 A에는 해당 기능이 등록된 `docs/roadmap.md`와 작성된 헌법도 필요합니다.

#### Core commands

| 요청문 | 실행 단계 |
| :--- | :--- |
| `헌법 작성` / `헌법 갱신` | Constitution |
| `실행 A: <기능>` | Specify → Clarify |
| `실행 A: <기능>, kickoff/<feature-slug>.md 참고` | 착수 문서를 반영하여 Specify → Clarify |
| `실행 B` | Plan → Checklist → Tasks → Analyze |
| `실행 C` | 사전 확인 → 다음 미완료 Task 하나 구현 |
| `실행 C: implement` | 사전 확인 → 남은 모든 Task 구현 |
| `converge` | 수렴 검증 (해당 명령이 설치된 경우) |

<details>
<summary><b>🎯 Task 범위 지정 및 간소화 모드</b></summary>

| 요청문 | 동작 |
| :--- | :--- |
| `실행 C: T012` | 지정 Task 하나 구현 |
| `실행 C: T012–T015` | 지정 범위의 Task 구현 |
| `실행 C: phase 2` | 지정 Phase 구현 |
| `실행 A: <기능>, 가볍게` | Specify만 실행 |
| `실행 B, 가볍게` | Plan → Tasks만 실행 |

</details>

<details>
<summary><b>🔄 재실행 · 상태 확인 · 작업 인계</b></summary>

| 요청문 | 동작 |
| :--- | :--- |
| `plan부터 재실행` | Plan부터 해당 Run의 마지막 단계까지 재실행 |
| `상태 확인` | 현재 진행 상태와 다음 실행 안내 (파일 변경 없음) |
| `이어받기` | 이전 세션의 상태 복원 및 재개 지점 제안 후 승인받아 진행 |
| `영향 분석: <변경 사항>` | 영향받는 문서·코드 및 수정 순서 분석 |

</details>

각 Run은 요청 범위가 끝나면 멈추며, 다음 Run을 자동 실행하지 않습니다. 요청문은 영어로도 사용할 수 있습니다.

[📖 Skill reference](./spec-run/SKILL.md) · [Run guide](./spec-run/references/runs.md)

---

<a name="workflow"></a>

## 🔗 Better Together

**DocFlow는 프로젝트의 큰 틀을, Spec Run은 기능의 상세 설계와 구현을 담당합니다.**

<p align="center">
  <img src="./assets/readme/workflow.svg" alt="DocFlow에서 프로젝트 설계 문서를 작성하고 Spec Run에서 Constitution, Run A, Run B, Run C, Converge로 이어지는 개발 워크플로" width="1040">
</p>

DocFlow는 단독으로 사용할 수 있습니다. 두 스킬을 함께 사용할 때 프로젝트 수준 변경이 필요하면 Spec Run에서 영향 분석 후 DocFlow로 돌아가 상위 설계 문서를 갱신합니다.

---

<div align="center">
  <sub>Design with clarity. Build with confidence.</sub>
</div>
