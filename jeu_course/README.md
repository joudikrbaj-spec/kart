# Jeu de course 2D

Jeu de course à deux joueurs sur un seul clavier, inspiré de Trackmania et Mario Kart (projet de programmation orientée objet 2026, pygame, architecture MVC).

## Installation et lancement

```
pip install -r requirements.txt
python main.py
```

Lancer la commande depuis le dossier du projet.

## Commandes

| Action | Joueur 1 | Joueur 2 |
|---|---|---|
| Accélérer | Z ou W | Flèche haut |
| Freiner / reculer | S | Flèche bas |
| Tourner à gauche | Q ou A | Flèche gauche |
| Tourner à droite | D | Flèche droite |

Menus : Entrée pour valider, Haut / Bas pour choisir le circuit, Échap pour revenir en arrière.

## Règles

Les deux voitures partent côte à côte derrière la ligne d'arrivée et roulent dans le sens horaire. Il faut franchir le point de passage doré, puis la ligne d'arrivée, pour gagner un tour. Le premier joueur qui termine le nombre de tours du circuit gagne. Si une voiture tombe dans le vide, elle revient à son dernier point de passage avec une vitesse nulle.

## Périmètre du projet

Ce projet est réalisé seule, avec l'accord de l'enseignant : environ la moitié des fonctionnalités de l'énoncé est visée. Les fonctionnalités de base sont présentes sous une forme simple :

- Dynamique de la voiture : accélération, freinage, marche arrière, braquage, dérapage automatique selon le terrain, frottements de l'air et du terrain.
- Terrains : route, herbe, terre, glace, vide.
- Blocs : départ, points de passage, ligne d'arrivée, boosts.
- Interface : menu principal, choix du circuit (deux circuits), affichage du circuit et des voitures, barre avec le nombre de tours, écran de victoire.

Ne sont pas implémentés : objets (items), personnalisation des voitures, blocs à effets spéciaux, retour manuel au dernier point de passage, terrains infranchissables.

## Organisation du code (MVC)

- `model/` : voiture et physique (`car.py`), terrains (`terrain.py`), blocs (`blocks.py`), cases (`road_tile.py`), circuits (`circuit.py`), état de la course (`race_coordinator.py`), état global du jeu (`game_model.py`).
- `view/` : affichage avec pygame (`game_view.py`).
- `controller/` : lecture du clavier et boucle de jeu (`input_handler.py`, `game_controller.py`).

## Déclaration d'utilisation des outils d'IA

### Déclaration d'utilisation des outils d'intelligence artificielle

**1. Traduction et compréhension du sujet**

J'ai utilisé ChatGPT pour traduire et expliquer les consignes du projet, car ma maîtrise du français ne me permettait pas toujours de comprendre précisément toutes les exigences. Je me suis notamment appuyée sur le sujet initial et sur les explications données par l'enseignant dans ses e-mails.

**2. Aide à la conception et compréhension de l'architecture**

J'ai commencé par ouvrir les fichiers de départ fournis par l'enseignant, les exécuter et observer les résultats obtenus. J'ai ensuite essayé de comprendre progressivement le rôle de chaque fichier et le fonctionnement général du programme.

J'ai utilisé ChatGPT pour étudier les fichiers un par un, expliquer le code ligne par ligne et comprendre l'organisation du projet, notamment la répartition des responsabilités entre les différentes parties de l'architecture MVC (Model, View, Controller).

**3. Aide à l'écriture du code**

J'ai essayé d'implémenter moi-même les différentes fonctionnalités à partir du code de départ fourni par l'enseignant. Mon objectif était de réaliser environ la moitié des fonctionnalités demandées. Cependant, certaines fonctionnalités supplémentaires se sont révélées nécessaires pour assurer la cohérence et le fonctionnement global du jeu.

J'ai utilisé des outils d'intelligence artificielle comme assistance à la programmation, particulièrement pour le fichier `game_view.py`, dont la réalisation était complexe pour moi. L'IA m'a également aidée à implémenter certaines fonctionnalités supplémentaires que je n'arrivais pas à réaliser seule.

**4. Débogage et correction des erreurs**

J'ai rencontré de nombreuses erreurs pendant le développement. J'ai utilisé ChatGPT pour analyser les messages d'erreur, comprendre leur origine et proposer des corrections. J'ai ensuite testé les modifications et poursuivi le travail progressivement.

**5. Commentaires et docstrings**

J'ai d'abord préparé mes propres idées et indications pour expliquer le rôle des différentes parties du code. J'ai ensuite utilisé ChatGPT pour reformuler ces commentaires en français correct et les rendre plus précis et plus explicatifs.

**Dessiner le diagramme de classes UML :**

**Dessiner le diagramme de classes UML et organiser l’architecture du projet :**

Après avoir compris les premiers fichiers fournis par l’enseignant, j’ai réalisé moi-même un premier schéma pour visualiser l’organisation générale du projet et planifier les différentes étapes de développement.

C’est une méthode de travail que j’utilise habituellement dans mes études. Lorsque j’apprenais le C++, ou lorsque je devais réaliser un projet ou résoudre un exercice, j’avais toujours tendance à commencer par construire une vue d’ensemble, sous forme de carte mentale ou de schéma, avant d’entrer dans les détails. Cela me permet de mieux comprendre ce que je dois faire, comment organiser mon travail et comment les différentes parties sont liées entre elles.

Au fur et à mesure de l’avancement du projet, je revenais régulièrement à mon schéma pour le compléter, ajouter les nouvelles fonctionnalités et établir les liens avec les éléments déjà existants. Certaines de mes propositions étaient correctes, tandis que pour d’autres, j’avais des difficultés à déterminer où les intégrer dans l’architecture ou dans quel fichier placer le code correspondant.

C’est notamment sur ces points que ChatGPT m’a aidée : à comprendre où organiser certaines fonctionnalités, comment répartir le code entre les différents fichiers et comment construire les liens entre les nouvelles fonctionnalités et les éléments déjà présents. Je me suis ainsi appuyée sur mon schéma tout au long du développement pour garder une vision globale du projet et mieux comprendre son évolution.