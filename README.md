# Projet Python - Jeu de Course 2D (CIMES)

Jeu de course de voitures en 2D pour deux joueurs realise en Python avec `pygame`, structure selon le patron **Modele - Vue - Controleur (MVC)**.

## Prerequis et installation

1. Cloner le depot :
```bash
git clone https://github.com/anthonysab1/Projet-Python.git
cd Projet-Python
```

2. Installer les dependances :
```bash
pip install -r requirements.txt
```

## Lancement du jeu

Depuis le dossier `marioo_kart` :
```bash
cd marioo_kart
python main.py
```

Pour executer les tests du modele:
```bash
cd marioo_kart
python test_model.py
```

## Commandes

### Dans les menus
- Entree : lancer la course / reprendre / rejouer
- Echap : mettre en pause / revenir au menu / quitter depuis le menu principal
- R (en pause) : recommencer la course
- M (en pause) : revenir au menu principal

### En course (2 joueurs sur un seul clavier)
- **Joueur 1 (voiture rouge)** :
  - Avancer / accelerer : `Z` ou `W`
  - Freiner / reculer : `S`
  - Tourner a gauche / droite : `Q` (ou `A`) / `D`
- **Joueur 2 (voiture bleue)** :
  - Avancer / accelerer : `Fleche Haut`
  - Freiner / reculer : `Fleche Bas`
  - Tourner a gauche / droite : `Fleche Gauche` / `Fleche Droite`

## Fonctionnalites implementees

- **Physique des voitures** : acceleration, freinage progressif, marche arriere (avec braquage inverse), frottements de l'air, et derapage automatique lorsque le vecteur vitesse diverge de l'orientation.
- **5 types de terrains** sur le parcours Prairie Classique :
  - `Route` : forte traction, derapage difficile, forts frottements en derapage.
  - `Herbe` : traction moyenne, derapage facile, frottements importants.
  - `Terre` : traction moyenne, derapage tres facile, frottements intermediaires.
  - `Glace` : faible traction, derapage quasi permanent, presque aucun frottement.
  - `Vide` (et exterieur de la carte) : teleporte la voiture au dernier point de passage avec vitesse nulle.
- **Blocs du circuit** :
  - `1` / `2` : positions de depart des deux joueurs.
  - `C1`, `C2`, `C3` : points de passage obligatoires dans l'ordre.
  - `B` : bloc nitro (boost temporaire d'acceleration et de vitesse).
  - `L` : ligne d'arrivee (incremente le compteur de tours apres validation des checkpoints).

## Architecture du projet (MVC)

```text
marioo_kart/
├── main.py                     # Point d'entree du jeu
├── constants.py                # Constantes physiques, terrains, etats et couleurs
├── test_model.py               # Tests non graphiques du modele
├── controller/
│   ├── game_controller.py      # Boucle principale et gestion des etats / entrees
│   └── input_handler.py        # Lecture clavier pour J1 et J2
├── model/
│   ├── car.py                  # Physique 2D, drift, nitro et progression de la voiture
│   ├── circuit.py              # Grille 2D, chargement de layout et detection terrain
│   ├── game_model.py           # Etat global de la course, collisions et vainqueur
│   └── road_tile.py            # Representation d'une case (terrain + bloc)
└── view/
    └── game_view.py            # Affichage Pygame (menus, piste, voitures, HUD, pause)
```

## Declaration d'utilisation des outils d'IA

- Aide dans la phase de conception : Aide ponctuelle pour verifier la decomposition du vecteur vitesse pour le derapage.
- Ecrire du code : Relecture et adaptation de la physique de glisse / collisions.
- Debogage : Aide pour corriger les erreurs de grille et de syntaxe initiales.
- Ecrire des commentaires : Relecture et harmonisation des docstrings.

