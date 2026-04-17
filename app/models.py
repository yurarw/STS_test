from dataclasses import dataclass


@dataclass(frozen=True)
class OCRLine:
    text: str
    box: tuple[int, int, int, int]

    @property
    def cy(self) -> float:
        return (self.box[1] + self.box[3]) / 2


@dataclass(frozen=True)
class PersonName:
    surname: str | None = None
    name: str | None = None
    patronymic: str | None = None


@dataclass(frozen=True)
class DocumentProcessingResult:
    image: str
    person_name: PersonName

    def to_dict(self) -> dict:
        return {
            "image": self.image,
            "surname": self.person_name.surname,
            "name": self.person_name.name,
            "patronymic": self.person_name.patronymic,
        }
