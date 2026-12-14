<div align="center">

# Agent Skills

프로젝트·연구 문서 관리 및 Spec Kit 실행을 위한 Agent Skills 모음.

![Agent Skills](https://img.shields.io/badge/Agent_Skills-24292f?style=flat-square)
![Documentation](https://img.shields.io/badge/Documentation-0d9488?style=flat-square)
![Spec--Driven Development](https://img.shields.io/badge/Spec--Driven_Development-6366f1?style=flat-square)

[Skills](#skill-catalog) · [Installation](#installation) · [Workflow](#workflow) · [한국어 스킬 원문](./translation_Ko/)

</div>

---

<a name="skill-catalog"></a>

## 🧩 Skills

| Skill | Description | Source |
| :--- | :--- | :---: |
| **[DocFlow](#docflow)** | 프로젝트·연구 설계 문서 작성 및 관리 | [SKILL.md](./docflow/SKILL.md) |
| **[Spec Run](#spec-run)** | Spec Kit 실행 절차 및 작업 범위 관리 | [SKILL.md](./spec-run/SKILL.md) |

<a name="installation"></a>

## 📦 Installation

[Skills CLI](https://github.com/vercel-labs/skills)를 이용한 스킬별 설치.

```bash
# DocFlow
npx skills add https://github.com/seoljaehun/Skills/tree/main/docflow

# Spec Run
npx skills add https://github.com/seoljaehun/Skills/tree/main/spec-run
```

Node.js 필요. 설치 시 사용할 에이전트 선택. 전역 설치는 `-g` 옵션 사용.

한국어 번역본: [`translation_Ko/`](./translation_Ko/) (영문·한국어 버전 중복 설치 불필요).

---

<a name="docflow"></a>

## 📝 DocFlow

`Project & Research Documentation`

프로젝트 및 연구 설계 문서의 작성·갱신·검토를 위한 스킬. 프로젝트 전체 설계와 개별 기능 설계를 분리하여 Markdown 문서로 관리.

**Features**

- 프로젝트 요구사항·아키텍처·설계 결정·로드맵 관리
- 연구 질문·가설·실험 설계·평가 기준 정의
- 주요 결정 사항에 대한 사용자 승인 및 문서 간 일관성 검토
- 정보 중복 방지 및 단일 정본 관리
- 기능·실험 착수 문서 작성 및 작업 인계

### Usage

DocFlow 선택 후 자연어로 요청.

| 요청문 | 동작 |
| :--- | :--- |
| `프로젝트 문서 작성` | 프로젝트 전체 설계 문서 작성 |
| `연구 문서 작성` | 연구·실험 설계 문서 작성 |
| `문서 갱신: <변경 사항>` | 기존 문서의 해당 부분 수정 |
| `문서 검토` | 누락·중복·충돌 검토 및 판정 |
| `기능 문서 작성: <기능>` | 기능 상세 문서 작성 (외부 기능 명세 도구 미사용 시) |
| `착수 문서 작성: <기능 또는 실험>` | 개발·실험 착수에 필요한 인계 자료 작성 |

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

프로젝트 범위에 따라 필요한 문서만 생성. 코드 구현, 실험 수행 및 결과 분석은 지원 범위에서 제외.

[📖 Skill reference](./docflow/SKILL.md) · [Document guide](./docflow/references/doc-guide.md)

---

<a name="spec-run"></a>

## ⚙️ Spec Run

`Structured Spec-Driven Development`

DocFlow의 프로젝트 설계 문서를 기반으로 [Spec Kit](https://github.com/github/spec-kit)의 실행을 관리하는 스킬. Spec Kit 자체를 대체하지 않으며 실행 순서, 작업 범위, 사용자 승인 및 세션 간 인계를 관리.

**Features**

- Run A/B/C 단위 실행 및 작업 범위 지정
- 프로젝트 설계와 기능 명세 간 일관성 검토 및 변경 영향 분석
- 미결정 사항 또는 충돌 발생 시 실행 중단 및 사용자 확인
- `progress.md` 체크포인트를 통한 세션·에이전트 간 작업 인계

### Usage

> [!IMPORTANT]
> 프로젝트 폴더를 연 CLI 에이전트에서 사용. Spec Kit 및 `docs/project-overview.md` 필요. 실행 A는 `docs/roadmap.md`와 헌법(Constitution) 작성 후 실행.

#### Core commands

| 요청문 | 실행 단계 |
| :--- | :--- |
| `헌법 작성` / `헌법 갱신` | Constitution |
| `실행 A: <기능>` | Specify → Clarify |
| `실행 A: <기능>, kickoff/<feature-slug>.md 참고` | Specify → Clarify (착수 문서 반영) |
| `실행 B` | Plan → Checklist → Tasks → Analyze |
| `실행 C` | 사전 확인 → 다음 미완료 Task 1개 구현 |
| `실행 C: implement` | 사전 확인 → 남은 모든 Task 구현 |
| `converge` | 수렴 검증 (해당 명령이 설치된 경우) |

<details>
<summary><b>🎯 Task 범위 지정 및 간소화 모드</b></summary>

| 요청문 | 동작 |
| :--- | :--- |
| `실행 C: T012` | 지정 Task 1개 구현 |
| `실행 C: T012–T015` | 지정 범위 내 Task 구현 |
| `실행 C: phase 2` | 지정 Phase 구현 |
| `실행 A: <기능>, 가볍게` | Specify만 실행 |
| `실행 B, 가볍게` | Plan → Tasks만 실행 |

</details>

<details>
<summary><b>🔄 재실행 · 상태 확인 · 작업 인계</b></summary>

| 요청문 | 동작 |
| :--- | :--- |
| `plan부터 재실행` | Plan부터 해당 Run의 마지막 단계까지 재실행 |
| `상태 확인` | 진행 상태 및 다음 단계 확인 (파일 변경 없음) |
| `이어받기` | 이전 세션 상태 복원 및 재개 지점 제안 |
| `영향 분석: <변경 사항>` | 변경 대상 문서·코드 및 수정 순서 분석 |

</details>

각 Run은 요청 범위까지만 실행. 다음 Run 자동 실행 없음. 영문 요청문도 사용 가능.

[📖 Skill reference](./spec-run/SKILL.md) · [Run guide](./spec-run/references/runs.md)

---

<a name="workflow"></a>

## 🔗 Workflow

DocFlow: 프로젝트·연구 설계 문서 관리 / Spec Run: 기능 명세·설계·구현·검증

<p align="center">
  <img src="./assets/readme/workflow.svg" alt="DocFlow에서 프로젝트 설계 문서를 작성하고 Spec Run에서 Constitution, Run A, Run B, Run C, Converge로 이어지는 개발 워크플로" width="100%">
</p>

DocFlow는 단독 사용 가능. 두 스킬을 함께 사용할 경우, 프로젝트 수준의 설계 변경은 Spec Run에서 영향 분석 후 DocFlow에서 상위 문서 갱신.
