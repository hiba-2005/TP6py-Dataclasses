# TP6 : Dataclasses en Python

###Objectif du TP

Ce TP a pour but d'apprendre à utiliser le décorateur @dataclass pour créer des classes de données immuables, comparables et sérialisables en JSON.

Le TP se compose de deux exercices : Livre et Film.

### Exercice 1 : Classe Livre

####Spécifications

La classe Livre doit contenir les attributs suivants :

    titre : str

     auteur : str

    annee : int

    prix : float

#### Contraintes

-Les objets doivent être immuables (frozen=True).

-Utilisation de slots=True pour limiter l'utilisation mémoire.

-Une méthode to_json() doit renvoyer la représentation JSON de l'objet.


### Résultat visuel
<div align="center"> <img src="image/Exercice1.jpg" alt="Résultat Exercice 1" width="1000"/> <p><em>Figure 1</em></p> </div>

### Exercice 2 : Classe Film

### Spécifications

La classe Film doit contenir les attributs suivants :

    titre : str

    realisateur : str

    annee : int

    note : float (comprise entre 0 et 10)

#### Contraintes techniques

Les objets doivent être immuables : frozen=True.

Optimisation mémoire : slots=True.

Comparaison automatique par la note (ordre naturel) : order=True.

Méthode to_json() pour sérialiser l'objet.

Méthode est_classique() renvoyant True si annee < 2000.

### Résultat visuel
<div align="center"> <img src="image/Exercice2.jpg" alt="Résultat Exercice 2" width="1000"/> <p><em>Figure 2</em></p> </div>

Utilisation de slots=True pour limiter l'utilisation mémoire.

Une méthode to_json() doit renvoyer la représentation JSON de l'objet.
