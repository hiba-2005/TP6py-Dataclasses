from dataclasses import dataclass, asdict
import json

@dataclass(frozen=True, slots=True, order=True)
class Film:
    note: float      
    titre: str
    realisateur: str
    annee: int

    def __post_init__(self):

        if not (0 <= self.note <= 10):
            raise ValueError("La note doit être entre 0 et 10.")

    def to_json(self):
        """Sérialise l'objet Film en JSON."""
        return json.dumps(asdict(self), ensure_ascii=False)

    def est_classique(self):
        """Retourne True si le film est d'avant l'année 2000."""
        return self.annee < 2000

    @staticmethod
    def from_json(json_str):
        """Recrée un Film à partir d'une chaîne JSON."""
        data = json.loads(json_str)
        return Film(
            note=data["note"],
            titre=data["titre"],
            realisateur=data["realisateur"],
            annee=data["annee"]
        )

film = Film( 9.0, "The Lord of the Rings: The Fellowship of the Ring", "Peter Jackson", 2001)

print(film.to_json())          
print(film.est_classique())    