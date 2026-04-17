from .config import FioExtractorConfig
from .models import OCRLine, PersonName
from .text_utils import normalized_contains, normalize_homoglyphs


class FioExtractor:
    def __init__(self) -> None:
        self._config = FioExtractorConfig()

    def _find_anchor_line(self, lines: list[OCRLine]) -> OCRLine | None:
        for line in lines:
            if any(
                normalized_contains(marker, line.text)
                for marker in self._config.anchor_markers
            ):
                return line
                
        return None

    def _collect_lines_below_anchor(
        self,
        lines: list[OCRLine],
        anchor_line: OCRLine,
    ) -> list[OCRLine]:
        candidate_lines: list[OCRLine] = []

        for line in sorted(
            (line for line in lines if line.cy > anchor_line.cy),
            key=lambda line: line.cy,
        ):
            if any(
                normalized_contains(marker, line.text)
                for marker in self._config.stop_markers
            ):
                break
            if any(
                normalized_contains(marker, line.text)
                for marker in self._config.skip_markers
            ):
                continue
            candidate_lines.append(line)

        return candidate_lines

    def _extract_full_name_parts(self, lines: list[OCRLine]) -> list[str]:
        person_values: list[str] = []

        for line in lines:
            normalized_text = normalize_homoglyphs(line.text.strip().upper())
            if not normalized_text.isalpha():
                continue
            if any("A" <= char <= "Z" for char in normalized_text):
                continue

            person_values.append(normalized_text)
            if len(person_values) == self._config.expected_line_count:
                break

        return person_values
    
    def extract_person_full_name(self, lines: list[OCRLine]) -> PersonName:
        anchor_line = self._find_anchor_line(lines)
        if anchor_line is None:
            return PersonName()

        candidate_lines = self._collect_lines_below_anchor(lines, anchor_line)
        person_values = self._extract_full_name_parts(candidate_lines)
        return PersonName(
            surname=person_values[0] if len(person_values) > 0 else None,
            name=person_values[1] if len(person_values) > 1 else None,
            patronymic=person_values[2] if len(person_values) > 2 else None,
        )
