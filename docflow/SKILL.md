---
name: docflow
description: Use when a user wants to draft, update, organize, or review Markdown project documentation and research or experiment planning documents based on conversations, decisions, requirements, and existing files (프로젝트 문서, 연구 명세서, 실험 설계, 요구사항). Also use when preparing those documents for a separate coding agent.
---

# DocFlow

프로젝트·연구·실험의 **사전 문서**를 현재 대화와 접근 가능한 자료에 근거해 작성·갱신·검토한다. 문서 종류와 수는 실제 필요에 따라 정하며, Codex의 공식 GitHub Spec Kit 작업에 전달할 근거를 남긴다.

## 범위

- 담당: 프로젝트 개요, 요구사항, 아키텍처, 로드맵, 연구 개요, 실험 설계, 평가 계획, 필요 시 결정 기록.
- 담당: 기존 문서 부분 갱신, 문서 간 요구사항 추적, 충돌·누락 검토, Codex 인계 요청문 작성.
- **비담당:** `spec.md`, `plan.md`, `tasks.md`, 코드 구현, 실행 결과, `results.md`, 실험 후 분석, Git push/PR.
- 공식 Spec Kit 단계를 **대체하거나 실행했다고 주장하지 않는다**. 기능 `spec.md`는 Codex의 `$speckit-specify`가, 이후 `plan.md`·`tasks.md`는 `$speckit-plan`·`$speckit-tasks`가 담당한다.
- `.specify/`, `.agents/skills/speckit-*`, `specs/` 내부 공식 산출물·상태를 이 스킬이 생성하거나 수정하지 않는다.

## 공통 순서

1. **요청 파악:** `Create`, `Update`, `Review`, `Handoff` 모드를 정하고 사용자가 문서 종류·개수를 지정했는지 확인한다.
2. **맥락 분석:** [context-analysis.md](references/context-analysis.md)를 읽고, 볼 수 있는 대화·첨부·허가된 프로젝트 파일만 확인한다. 읽지 못한 과거 대화나 파일을 읽었다고 가정하지 않는다.
3. **문서 선택:** [document-routing.md](references/document-routing.md)로 필요한 최소 문서 목록과 경로를 정한다. 사용자는 Reference 이름을 언급할 필요가 없다.
4. **작성:** 프로젝트는 [project-docs.md](references/project-docs.md), 연구·실험은 [research-docs.md](references/research-docs.md)를 읽고 관련 `assets/templates/`만 사용한다. 혼합 작업이면 둘 다 읽는다.
5. **연결·갱신:** 문서가 여럿이거나 기존 문서 수정이면 [traceability.md](references/traceability.md)를 읽어 ID·출처·중복·파급 영향을 정리한다.
6. **검증:** [validation.md](references/validation.md)를 읽고 본문을 검토한다. 로컬 접근·Python 실행이 가능하면 **프로젝트 폴더가 아닌 이 스킬의 `SKILL.md`가 있는 디렉터리**에서 `scripts/validate_documents.py`의 절대 경로를 구성해 실행한다. 현재 작업 디렉터리를 스킬 폴더라고 가정하지 않는다.
7. **인계:** Codex 진행을 희망하면 [handoff.md](references/handoff.md)를 읽고, 현재 진행 단계와 실제 존재하는 산출물을 확인해 공식 Spec Kit 흐름 중 필요한 단계의 요청문을 제공한다. 전체 흐름을 요청하면 단계 순서와 선행 산출물의 연결을 함께 안내한다.

## 공통 판단 기준

- 사항을 `확정`, `제안`, `미결정`, `가정`, `폐기/대체`로 구분한다. 수치·도구·실험 결과를 지어내지 않는다.
- 프로젝트 목적·범위, 주요 기능, 연구 가설, 실험 성공 기준, 안전 제약 등 **결과를 실질적으로 바꾸는 정보**가 빠졌거나 충돌하면 질문한 후 확정한다. 문체·제목·사소한 형식은 합리적인 기본값을 적용한다. 핵심 정보를 가정만으로 확정하지 않는다.
- “프로젝트 문서를 작성해줘”처럼 포괄적인 요청에는 문서 종류와 개수를 자동 판단해 제안한다. 중대한 문서 분리·저장 경로 선택은 사용자에게 확인한다.
- 초안 또는 수정할 부분을 보여주고 승인받아 저장한다. 사용자가 명시적으로 즉시 작성·저장을 승인했다면 그 범위에서 진행하고 선택·변경사항을 요약한다.
- `Update`에서는 **같은 목적의 정본 파일 하나를 계속 수정**한다. 개정판이라는 이유만으로 `-v2.md`를 만들지 않는다. 독립 실험·별도 문서 목적일 때만 새 경로를 만든다.
- 기존 파일 수정 전 정본의 전체 내용과 ID·링크를 확인한다. 변경 대상·변경 전후 차이를 식별하고, 관련 없는 내용·ID를 보존한다. 수정 전후에 사라진 요구사항과 참조 관계를 점검하며 의도하지 않은 삭제를 되돌리거나 사용자에게 보고한다. 다른 파일 삭제·이동이나 자동 버전 커밋은 수행하지 않는다.
- 읽기·쓰기 권한이 없으면 초안으로 전달한다. 실제 Windows 폴더에 저장하지 못했는데 저장했다고 보고하지 않는다.

## Reference 선택

| 상황 | 읽을 Reference |
| --- | --- |
| 모든 요청 | `context-analysis.md`, `document-routing.md`, `validation.md` |
| 프로젝트 문서 | `project-docs.md` |
| 연구·실험 문서 | `research-docs.md` |
| 여러 문서와 갱신 | `traceability.md` |
| Codex 전달 | `handoff.md` |

## 응답과 검증

- 문서 목록·선택 이유, 확정/미결정 사항, 실제 본문 또는 변경 요약을 필요한 만큼만 제시한다.
- 실제 저장한 경우에만 정확한 파일 경로를 안내한다. 사용자의 언어와 프로젝트 용어를 일관되게 따른다.
- 검증은 `PASS`/`WARNING`/`BLOCKED`로 기록한다. 자체 점검을 공식 Spec Kit 검증이나 코드 구현 성공으로 표현하지 않는다.
