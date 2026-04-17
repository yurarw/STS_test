from pathlib import Path
from rapidocr import RapidOCR, EngineType, LangRec, ModelType, OCRVersion

from .models import OCRLine


class RapidOCRService:
    def __init__(self) -> None:
        self._ocr = RapidOCR(
            params={
                "Det.engine_type": EngineType.ONNXRUNTIME,
                "Rec.engine_type": EngineType.ONNXRUNTIME,
                "Rec.lang_type": LangRec.CYRILLIC,
                "Rec.model_type": ModelType.MOBILE,
                "Rec.ocr_version": OCRVersion.PPOCRV5,
            }
        )

    def extract_lines(self, image_path: str | Path) -> list[OCRLine]:
        result = self._ocr(str(image_path))
        if (
            result is None
            or result.boxes is None
            or result.txts is None
            or result.scores is None
        ):
            return []

        return [
            OCRLine(
                text=text,
                box=self._to_rectangle(box)
            )
            for text, box in zip(result.txts, result.boxes)
        ]

    @staticmethod
    def _to_rectangle(box: list[list[int]]) -> tuple[int, int, int, int]:
        x_values = [int(point[0]) for point in box]
        y_values = [int(point[1]) for point in box]
        return min(x_values), min(y_values), max(x_values), max(y_values)
