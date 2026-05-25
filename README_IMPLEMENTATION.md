# Transformer Character Builder (구현 문서)

`README.md`의 서술형 비전을 실제로 다룰 수 있도록, 콘솔 기반 챗봇형 설계 도구를 추가했습니다.

## 실행 방법

```bash
python3 app.py
```

## 기능

- 설계 단계를 `탐색 → 모방 → 개조 → 결과`로 분리.
- 단계별 질문을 통해 캐릭터 사양(역할, 세계관, 변신 형태, 소재, AI 성격, 안전원칙 등) 수집.
- 입력 내용을 하나의 캐릭터 스펙 JSON으로 저장 (`outputs/*.json`).
- 스펙 작성 완성도 점수(`completion_score`) 자동 계산.

## 산출물 예시

저장되는 JSON에는 아래 핵심 필드가 포함됩니다.

- `name`, `role`, `origin_story`
- `alt_mode`, `body_materials`, `combat_style`
- `movement_system`, `ai_personality`, `speech_style`, `utility_skills`
- `safety_rules`, `printing_notes`, `final_goal`

## 주의

- 본 구현은 "캐릭터 설계/정의"를 위한 챗봇형 입력기입니다.
- 실제 3D 모델링/프린팅 파이프라인, 생체 조직 관련 내용은 포함하지 않았습니다.
