# Navigation Autonome Multi-Agents par Deep Q-Learning

Ce depot contient un framework complet d'Apprentissage par Renforcement (RL) concu pour apprendre a un essaim de drones a naviguer de maniere autonome dans un environnement en grille semi-aleatoire. Les agents doivent atteindre leurs objectifs dynamiques le plus rapidement possible tout en evitant des murs statiques et des obstacles mobiles.

Ce projet a remporte le 1er Prix du Hackathon Airbus.

## Vue d'ensemble du Framework

L'outil fournit un environnement gymnasium personnalise simulant une grille ou plusieurs quadricopteres evoluent simultanement. La topologie dynamique de l'environnement pose des defis de prise de decision complexes, necessitant le traitement de donnees sensorielles en temps reel.

### Structure du Projet
* env.py : Contient l'environnement Multi-Agent personnalise (MazeEnv), gerant la physique, la generation structurelle de la carte, la simulation des faisceaux LIDAR, ainsi que la fonction de recompense (compute_reward) integree directement ici pour des raisons de dependances avec l'etat.
* agent.py : Implementation principale de l'algorithme Deep Q-Learning (DQN), comprenant l'architecture du reseau de neurones et le buffer de rejouage (Replay Buffer).
* simulate.py : Orchestre les episodes de simulation, tant pour l'entrainement sequentiel que pour l'evaluation deterministe.
* config.json : Fichier de gestion des hyperparametres pour la configuration des cartes et les contraintes d'entrainement.

---

## Prerequis et Installation

Pour installer les bibliotheques et dependances necessaires a l'execution du projet, lancez la commande suivante :

    pip install -r requirements.txt

---

## Environnement et Espace d'Observation

### Espace d'Actions
A chaque iteration, chaque drone autonome peut selectionner l'une de ces 7 actions discretes :
* 0-4 : Deplacements spatiaux (Sur place, Avant, Arriere, Gauche, Droite).
* 5-6 : Rotations angulaires (Tourner a droite, Tourner a gauche) pour reorienter les systemes de detection.

### Espace d'Observation (Etat)
L'environnement restreint l'etat aux observations individuelles localisees afin de favoriser un comportement d'apprentissage decentralise :
* Cinematique de l'agent : Coordonnees, orientation (x, y, o) et statut operationnel.
* Coordonnees cibles : Position de la zone d'evacuation (x, y).
* Flux LIDAR : Donnees brutes provenant de 3 faisceaux actifs (Principal avant, Secondaire droit, Secondaire gauche) enregistrant la distance et la signature categorisee de l'obstacle detecte (0 : Vide, 1 : Mur, 2 : Obstacle Dynamique, 3 : Autre Agent).

---

## Ingenierie de la Recompense (Reward Design)

La fonction de recompense (compute_reward) est situee directement dans le fichier env.py pour des raisons de dependances liees a la mise a jour de l'environnement. Le systeme remplace les configurations de recompenses clairsemees (sparse rewards) par cette fonction dense et hautement personnalisee afin de maximiser la stabilite de l'apprentissage et d'eviter une convergence sous-optimale precoce.

### Matrice d'Attribution des Recompenses

| Evenement / Scenario | Valeur | Intention Strategique |
| :--- | :--- | :--- |
| Evacuation (Objectif) | +1.000 | Recompense terminale de succes |
| Collision (Desactivation) | -0.120 | Penalite critique d'echec |
| Proximite Mur | -0.030 | Evitement des bordures proportionnel a la distance |
| Proximite Menace Mobile | -0.040 | Marge de securite autour des obstacles dynamiques |
| Inactivite | -0.020 | Penalite contre les boucles passives (stalling) |
| Progression vers la Cible | +0.045 * distance | Recompense dense favorisant le rapprochement |
| Avancee Degagee | +0.055 | Bonus encourageant le deplacement actif vers l'avant |

---

## Algorithme Principal : Deep Q-Learning

Le systeme de controle sous-jacent implemente un Deep Q-Network (DQN) configure pour une execution multi-agents decentralisee.

### Composants Architecturaux

1. ReplayBuffer : Une memoire circulaire stockant les transitions. L'echantillonnage uniforme de fragments de batchs aleatoires permet de briser les schemas de correlation temporelle entre les trames consecutives de la simulation.
2. QNetwork : Un reseau de neurones artificiels profond a 3 couches utilisant des fonctions d'activation ReLU pour approximer les evaluations continues et non lineaires des valeurs action-etat.
3. Target Network : Un modele jumeau decouple, mis a jour periodiquement pour garantir que les cibles d'optimisation mathematique restent structurellement stationnaires pendant la descente de gradient.

La formulation de la mise a jour de la valeur cible suit l'equation de Bellman standard :

$$Q_{\text{cible}}=r+\gamma\max_{a'}Q_{\text{cible}}(s',a')$$

### Configuration des Hyperparametres

| Parametre | Valeur | Description |
| :--- | :--- | :--- |
| Taux d'Apprentissage (alpha) | 1e-3 | Pas de gradient optimise via Adam |
| Facteur d'Actualisation (gamma) | 0.9 | Poids mathematique attribue aux recompenses futures |
| Exploration (epsilon) | 1.0 -> 0.01 | Strategie Epsilon-Greedy decroissant lineairement a 0.995 |
| Taille du Batch | 32 | Taille des mini-batchs extraits de la memoire tampon |

---

## Strategie d'Entrainement Progressive (Curriculum Learning)

Afin de garantir une convergence rapide et une stabilite structurelle, une strategie d'apprentissage progressif a ete implementee :

1. Phase d'Echauffement : Les agents sont initialises dans des grilles simples et vides pour apprendre en toute securite la cinematique de base, le systeme de coordonnees et le suivi des objectifs.
2. Expansion de la Complexite : La topologie se complexifie progressivement en ajustant a la hausse la proportion de murs statiques tout en introduisant des obstacles mobiles localises.
3. Apprentissage par Transfert Continu : Les iterations chargent dynamiquement les fichiers de poids existants du modele (load_model), permettant aux agents de transferer leur architecture neuronale vers des environnements complexes sans subir d'oubli catastrophique.
