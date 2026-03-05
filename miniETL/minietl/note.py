from typing import Self


class Note(float):
    def __init__(self, value: float) -> None:
        if value < 0 or value > 20:
            raise ValueError(
                "la note que vous essayez de rentrer n'est pas entre 0 et 20"
            )
        float.__init__(value)

    @classmethod
    def from_user_input(cls) -> Self:
        val = input(
            "voulez vous rajouter un note entre 0 et 20  ou 'q' pour quitter ? "
        )
        if val.lower() == "q":
            raise RuntimeError
        return cls(float(val))
