from dataclasses import dataclass


@dataclass(frozen=True)
class FioExtractorConfig:
    anchor_markers: tuple[str, ...] = ("собственник",)
    stop_markers: tuple[str, ...] = ("республика", "край", "федерации")
    skip_markers: tuple[str, ...] = ("владелец", "собственник")
    expected_line_count: int = 3

