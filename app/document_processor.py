from pathlib import Path

from .fio_extractor import FioExtractor
from .models import DocumentProcessingResult
from .ocr_service import RapidOCRService


class DocumentProcessor:
    def __init__(self) -> None:
        self._ocr_service = RapidOCRService()
        self._fio_extractor = FioExtractor()

    def _process_image(self, image_path: Path) -> DocumentProcessingResult:
        ocr_lines = self._ocr_service.extract_lines(image_path)
        person_name = self._fio_extractor.extract_person_full_name(ocr_lines)
        return DocumentProcessingResult(
            image=str(image_path),
            person_name=person_name,
        )

    def process_directory(self, directory_path: Path) -> list[DocumentProcessingResult]:
        return [
            self._process_image(path)
            for path in sorted(directory_path.iterdir())
        ]
