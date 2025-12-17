from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Sequence


@dataclass
class LogSequenceValidator:
    expected_order: Sequence[str]

    def validate(self, lines: Iterable[str]) -> bool:
        if not self.expected_order:
            return True
        index = 0
        for line in lines:
            clean_line = line.strip()
            if not clean_line:
                continue
            current = self._extract_app_name(clean_line)
            expected = self.expected_order[index]
            if current != expected:
                return False
            index = (index + 1) % len(self.expected_order)
        return index == 0

    @staticmethod
    def _extract_app_name(line: str) -> str:
        parts = [segment.strip() for segment in line.split("|")]
        if len(parts) >= 4:
            return parts[2]
        raise ValueError("Log line does not conform to expected format")


__all__ = ("LogSequenceValidator",)
