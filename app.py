#!/usr/bin/env python3
"""Transformer character chatbot builder.

README의 프로젝트 방향(탐색/모방/개조/결과)을 반영해,
사용자가 원하는 트랜스포머 캐릭터를 단계별로 설계하고 JSON으로 저장한다.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, asdict, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List


@dataclass
class TransformerSpec:
    name: str = ""
    role: str = ""
    origin_story: str = ""
    alt_mode: str = ""
    body_materials: List[str] = field(default_factory=list)
    movement_system: str = ""
    ai_personality: List[str] = field(default_factory=list)
    speech_style: str = ""
    combat_style: str = ""
    utility_skills: List[str] = field(default_factory=list)
    safety_rules: List[str] = field(default_factory=list)
    printing_notes: str = ""
    final_goal: str = ""

    def completion_score(self) -> float:
        fields = [
            self.name,
            self.role,
            self.origin_story,
            self.alt_mode,
            ",".join(self.body_materials),
            self.movement_system,
            ",".join(self.ai_personality),
            self.speech_style,
            self.combat_style,
            ",".join(self.utility_skills),
            ",".join(self.safety_rules),
            self.printing_notes,
            self.final_goal,
        ]
        filled = sum(1 for x in fields if x.strip())
        return round((filled / len(fields)) * 100, 1)


class TransformerBuilderBot:
    def __init__(self) -> None:
        self.spec = TransformerSpec()
        self.phase_prompts: Dict[str, List[str]] = {
            "탐색": [
                "캐릭터 이름은 무엇인가요?",
                "이 캐릭터의 핵심 역할(예: 정찰/수호/의료)은 무엇인가요?",
                "탄생 배경 또는 세계관 원점 스토리를 적어주세요.",
            ],
            "모방": [
                "변신 형태(차량/항공기/중장비 등)를 지정해주세요.",
                "외형 소재(예: 티타늄, 카본, 세라믹)를 콤마(,)로 나눠 적어주세요.",
                "전투 스타일을 한 문장으로 설명해주세요.",
            ],
            "개조": [
                "이동/관절 시스템(예: 유압+서보, 근육형 액추에이터)을 설명해주세요.",
                "AI 성격 키워드 3~5개를 콤마(,)로 적어주세요.",
                "말투/대화 스타일을 적어주세요.",
                "유틸리티 기능(정비, 구조, 분석 등)을 콤마(,)로 적어주세요.",
                "안전 원칙(사람 보호 규칙)을 콤마(,)로 적어주세요.",
            ],
            "결과": [
                "3D 프린팅 또는 설계 도면 관점에서 핵심 메모를 적어주세요.",
                "이 캐릭터를 통해 달성하고 싶은 최종 목표를 적어주세요.",
            ],
        }

    def _assign_answer(self, phase: str, index: int, answer: str) -> None:
        if phase == "탐색":
            if index == 0:
                self.spec.name = answer
            elif index == 1:
                self.spec.role = answer
            elif index == 2:
                self.spec.origin_story = answer
        elif phase == "모방":
            if index == 0:
                self.spec.alt_mode = answer
            elif index == 1:
                self.spec.body_materials = [x.strip() for x in answer.split(",") if x.strip()]
            elif index == 2:
                self.spec.combat_style = answer
        elif phase == "개조":
            if index == 0:
                self.spec.movement_system = answer
            elif index == 1:
                self.spec.ai_personality = [x.strip() for x in answer.split(",") if x.strip()]
            elif index == 2:
                self.spec.speech_style = answer
            elif index == 3:
                self.spec.utility_skills = [x.strip() for x in answer.split(",") if x.strip()]
            elif index == 4:
                self.spec.safety_rules = [x.strip() for x in answer.split(",") if x.strip()]
        elif phase == "결과":
            if index == 0:
                self.spec.printing_notes = answer
            elif index == 1:
                self.spec.final_goal = answer

    def run(self) -> None:
        print("\n=== Android Cyborg Transformers Builder Bot ===")
        print("설계 단계: 탐색 → 모방 → 개조 → 결과")
        print("중간에 'quit' 입력 시 저장 없이 종료합니다.\n")

        for phase, questions in self.phase_prompts.items():
            print(f"\n[{phase}] 단계")
            for i, q in enumerate(questions):
                answer = input(f"- {q}\n> ").strip()
                if answer.lower() == "quit":
                    print("종료합니다.")
                    return
                self._assign_answer(phase, i, answer)

            print(f"진행률: {self.spec.completion_score()}%")

        self._show_summary()
        self._save()

    def _show_summary(self) -> None:
        print("\n=== 캐릭터 요약 ===")
        data = asdict(self.spec)
        for key, value in data.items():
            print(f"- {key}: {value}")
        print(f"- completion_score: {self.spec.completion_score()}%")

    def _save(self) -> None:
        save_dir = Path("outputs")
        save_dir.mkdir(parents=True, exist_ok=True)

        ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        safe_name = (self.spec.name or "unnamed").replace(" ", "_")
        out_path = save_dir / f"{safe_name}_{ts}.json"

        payload = asdict(self.spec)
        payload["completion_score"] = self.spec.completion_score()
        payload["created_at_utc"] = ts

        out_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"\n저장 완료: {out_path}")


if __name__ == "__main__":
    TransformerBuilderBot().run()
