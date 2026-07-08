# Hackathon : Reinforcement Learning for Drone Navigation

*Your task is to develop a Reinforcement Learning (RL) algorithm to teach drones how to autonomously navigate a grid environment, reaching their objective as quickly as possible while avoiding obstacles. The environment includes walls and dynamic obstacles, which the drones must avoid to successfully complete their mission.*

<img src="img/env.png" alt="Example of environment" style="width:300px; display: block; margin: 0 auto"/>

## 🌍 Project overview

This toolkit provides a simulated environment where your drones must navigate. The goal is for your drones to take optimal actions to reach their target swiftly while avoiding collisions with dynamic obstacles. The environment consists of walls and moving obstacles which can change positions every step.

This guide will walk you through the steps to get started, helping you use the provided toolkit to build and train your agent. The toolkit includes the following files:
- `requirements.txt` - lists the libraries and dependencies required to run the project;
- `teamname_hackathon.ipynb` - notebook to train and test your agent;
- `simulate.py` - runs simulation episodes either for train or for test;
- `env.py` - contains the environment setup and configuration;
- `agent.py` - contains the agent's policy and action selection logic;
- `reward.py` - contains the reward calculation function;
- `config.json` - configuration file for modifying environment and drone parameters.

## 📚 Prerequisites

Before you begin, ensure you have installed the necessary dependencies by running:
```bash
pip install -r requirements.txt
```

## ⚡ Quickstart

The `teamname_hackathon.ipynb` file is divided in two main sections:
- *1. Training*: the first cell will allow you to quickly run simulations for training within the environment using te parameters set in `config.json`. In the current implementation, the **agent's actions are selected randomly**, providing you with a reference model (i.e., no learning is applied).
- *2. Evaluation*: this section allows you to run tests with a fixed trained agent for multiple configuration and save the results in a `csv` file.

You can interrupt the simulation at any time using `Ctrl+C`.


## 🤖 Agents

The drones represent the agents in the environment. At each step, each agent must choose one of the following actions:
- stay steady;
- move forward;
- move backward;
- move left;
- move right;
- turn right;
- turn left.

Each agent is equipped with a LIDAR system (translucent beams) that scans its surroundings within a specified range:
- the main LIDAR scans in front of the agent with a longer range defined by `max_lidar_dist_main` in the `config.json`;
- the secondary LIDARs scan to the left and right, with a shorter range defined by `max_lidar_dist_second` in the `config.json`.

<img src="img/agents.png" alt="Goal cells" style="width:70px; display: block; margin: 0 auto"/> 

The agent retrieves the following `state` at each step:
- its own position and orientation (x, y, o);
- its status (0: still running, 1: evacuated, 2: deactivated);
- the position of its goal (x, y);
- the LIDAR data in the 3 directions (main, right, left):
    - the distance to the nearest obstacle (or the maximum LIDAR range if no obstacle is present);
    - the type of obstacle detected (0: no obstacle, 1: wall or grid boundary, 2: dynamic obstacle, 3: another agent).
- for each agent within the communication range:
    - their position and orientation;
    - their status;
    - their LIDAR data.

This state can be used as is for the policy and action selection but you can also modify it by combining informations or whatever. However, you cannot add informations that are not included in those observations.


Your goal is to build your own agent by modifying the class `MyAgent()` in the `agent.py` file. We recommand you to build inside this class the methods required to select an action like `get_action()` and to update the selection policy like `update_policy()`. 

For faster iterations or slower iterations, you can choose the `time.sleep()` between each iterations by changing the values in `simulate.py`: if you set `time.sleep(0)`, it will be instantaneous. The first time sleep in the functions `train()` and `evaluate()` is dedicated to the setup of the environment, and the second one is dedicated to the episode steps. 
To train without rendering which can slow down your iterations, you can put `render_mode=None` in the `config.json`.


## 🏙️ Environnement

The environment is defined in `env.py` generated semi-randomly using a seed. There are no restrictions on the environments to use during the training phase.

### **Starting Position and Goal Position**

Drones start in one of the four corners of the grid. The goal is always located in the opposite corner of the grid, marked by a green area. Drones must navigate to this goal.

<img src="img/goal.png" alt="Goal cells" style="width:30px; display: block; margin: 0 auto"/>

### **Obstacles**

**Walls** are randomly generated in each simulation as black squares. Collisions with walls deactivate the drones.

**Dynamic obstacles** are randomly generated as purple triangles, always located outside the start and goal zones. They can move in any of four directions or stay stationary each step. If any agent comes within a cell of a dynamic obstacle, it is deactivated.

<img src="img/dyn_obs.png" alt="Dynamic obstacles and danger zone around" style="width:50px; display: block; margin: 0 auto"/>


## ⚙️ Configuration

To train your agents and optimize their learning, you can modify the configuration parameters in the `config.json` file. The following parameters are available:
- `grid_size`: size of the environment grid;
- `walls_proportion`: proportion of walls inside the grid;
- `num_dynamic_obstacles`: number of dynamic obstacles;
- `num_agents`: number of drones;
- `communication_range`: maximum distance for communication between drones;
- `max_lidar_dist_main`: maximum range of the main LIDAR;
- `max_lidar_dist_second`: maximum range of the secondary LIDAR;
- `max_episodes`: maximum number of episodes before reset;
- `max_episodes_steps`: maximum number of steps per episode;
- `render_mode` (optional): rendering mode for Pygame (`"human"`) if `None`, no rendering;
- `seed` (optional): seed for fixed environment.

Refer to the *Evaluation* section for further details on evaluation configurations.


## 🎁 Reward

The reward function, located in `reward.py`, is used to provide feedback to agents based on their actions. The current implementation is basic but can be modified to improve learning. Here's how the current reward system works:
- a deactivated agent (due to a collision) receives a penalty of -100;
- an agent that reaches the goal receives a reward of +1000;
- for all other agents, a penalty of -0.1 per step is applied.

You are encouraged to modify this function to create a more optimal reward system to enhance your agent's learning performance.


## ✒️ Evaluation

On the 7th day of the hackathon at 00:01 AM, we will provide a folder with 10 evaluation configurations, such as `"eval_configs/config_1.json"`. You must run the section *2. Evaluation* of the `teamname_hackathon.ipynb` notebook to test your agent's performance on these configurations. 

Please rename the notebook with your team name and update the first cell with your team members' names.

### Deliverables
Before the end of the 7th day (11:59 PM), submit the following files in a `.zip` archive to contact.hackathon-ai.ah@airbus.com:
- `teamname_hackathon.ipynb` already ran with the outputs and notebook checkpoints;
- `agent.py` containing the updated action selection and policy functions;
- `reward.py` containing the updated reward function `compute_reward()`;
- `simulate.py` if any modification were made to `train()`;
- `reward_curve_per_episode.png` automatically generated by `train()`;
- `all_results.csv` automatically generated by the `evaluate()`;
- `averages.csv` generated by *2. Evaluation*;
- `README.md` documenting your code, modifications and training process;
- A 2-minutes video where you introduce your team and showcasing the solution you designed for a non-expert audience.

If the file size is too large to email, you may provide a WeTransfer link.

### Evaluation criteria
Your performance will be evaluated on the following:
- **75%** Performance accross 10 test evaluation environment (identical for all teams) with varying difficulty levels. Metrics recorded during 10 trials per environment include:
    - Number of steps
    - Cumulated rewards
    - Number of evacuated agents
    - Number of deactivated agents
    
  Objective: maximize the number of successfully evacuated agents, minimize deactivated agents, and complete tasks in the fewest steps possible. You will not know the test environment configuration before the last day and we ask you to not retrain your agents on those configuration. We will control if any doubt by retraining any agents following your training process. However, we provide you the range within which the parameters for these environments will be fixed:
    - `grid_size`: 10 to 30;
    - `walls_proportion`: 0.1 to 0.6;
    - `num_dynamic_obstacles`: 0 to 5;
    - `num_agents`: 4;
    - `communication_range`: 5 to 10;
    - `max_lidar_dist_main`: 5;
    - `max_lidar_dist_second`: 1 to 3.
- **5%** Reward function: the reward function should be well-designed and relevant to the task.
- **20%** Learning curve & strategy: the `train()` function will automatically generate `reward_curve_per_episode.png` displaying the reward curve over episodes. The most efficient learning agents will be rewarded, i.e. the ones that require fewer episodes to converge or reach an optimal state.


## 🏁 Good Luck!
We hope this will help you get started on your one-week journey to build intelligent drone navigation agent. Be creative with your approach, experiment with different algorithms, and don’t forget to have fun!

Feel free to reach out if you have any questions or need assistance during the hackathon at contact.hackathon-ai.ah@airbus.com

Happy coding! 


## CODE

## 🏆 Explication de la fonction `compute_reward`

### Objectif de la fonction
La fonction `compute_reward` est utilisée pour attribuer des récompenses aux agents en fonction de leur comportement dans l’environnement. Elle permet d’encourager les bonnes actions (comme atteindre l’objectif) et de pénaliser les mauvaises (comme les collisions ou l’inactivité). La fonction est situé dans le fichier env.py pour des raisons de dépendance.
---

### 📌 Paramètres et Retour

#### **Entrée :**
- `old_positions` *(list)* : Liste des anciennes positions des agents.

#### **Sortie :**
- **`rewards`** *(np.ndarray)* : Tableau contenant les récompenses attribuées à chaque agent.
- **`evacuated_agents`** *(Set[int])* : Ensemble des agents ayant atteint l’objectif.

---

### ⚙️ Mécanisme du Calcul des Récompenses

#### **1. Initialisation**
- Un tableau `rewards` est initialisé à zéro pour tous les agents.
- Un dictionnaire `REWARD_SCHEME` contient les valeurs des différentes récompenses et pénalités :
  - `goal`: Récompense lorsqu’un agent atteint son objectif.
  - `collision`: Pénalité en cas de collision.
  - `progress_coef`: Récompense pour la progression vers l’objectif.
  - `wall_penalty`: Pénalité lorsque l’agent est proche d’un mur.
  - `dynamic_penalty`: Pénalité en cas de proximité avec un obstacle mobile.
  - `inactivity`: Pénalité si l’agent ne bouge pas.
  - `encouragement_bonus`: Récompense pour encourager l’agent à avancer.

#### **2. Gestion des cas particuliers**
- Si l’agent **a déjà atteint son objectif**, il ne reçoit plus de récompenses.
- Si l’agent **est désactivé suite à une collision**, il reçoit une pénalité.
- Si l’agent **atteint l’objectif**, il reçoit une récompense de `+1.000` et est ajouté aux agents évacués.

#### **3. Récompense de progression**
- La distance entre l’ancienne position et l’objectif (`old_dist`) est comparée à la nouvelle (`new_dist`).
- La différence `(old_dist - new_dist)` est multipliée par `progress_coef` pour récompenser l’agent lorsqu’il se rapproche de l’objectif.

#### **4. Pénalité pour inactivité**
- Si l’agent **ne change pas de position** entre deux étapes, une pénalité est appliquée.

#### **5. Pénalité pour obstacles détectés avec le LIDAR**
- L’agent utilise **trois capteurs LIDAR** pour détecter des obstacles autour de lui.
- Si un obstacle **(mur ou objet mobile)** est détecté à une distance critique, une pénalité proportionnelle à la distance est appliquée.
- Si un obstacle est détecté dans la **direction  de déplacement**, la pénalité est plus forte.

#### **6. Bonus d’encouragement**
- Si l’agent **avance dans la bonne direction** et qu’aucun obstacle n’est détecté devant lui, un bonus est attribué.

---

### 📊 Attribution des Récompenses

| Situation | Récompense / Pénalité |
|-----------|----------------------|
| L’agent atteint l’objectif | `+1.000` |
| Collision avec un obstacle | `-0.120` |
| Proximité d’un mur | `-0.030` |
| Proximité d’un obstacle mobile | `-0.040` |
| L’agent ne bouge pas | `-0.020` |
| L’agent progresse vers l’objectif | `+0.045 * (old_dist - new_dist)` |
| L’agent avance correctement | `+0.055` |

---

### ✅ Importance de cette fonction
- Elle **guide l’apprentissage** de l’agent en lui attribuant des récompenses et pénalités adaptées.
- Elle **évite les comportements indésirables** comme l’inactivité et les collisions.
- Elle **utilise des capteurs LIDAR** pour ajuster dynamiquement les pénalités en fonction de la situation.
- Elle **encourage les déplacements optimaux** en donnant des bonus lorsque l’agent se dirige vers l’objectif.

Cette fonction est essentielle pour améliorer l’intelligence de l’agent et l’aider à apprendre les meilleures stratégies pour atteindre son objectif tout en évitant les obstacles. 


## Espace d'état

Nous avons également modifier la fonction get_state_agent en limitant les états des agents à leurs propres données pour dans un premier temps se concentrer sur l'apprentissage individuelle de chacun des agents, donc dans notre cas l'espace d'état se limite à la position de l'agent, son orientation, son statut, la position de son but et les données relatives aux 3 LIDARs.



## 🏆 Explication du fichier `agent.py`

Le fichier `agent.py` implémente un agent basé sur **Deep Q-Learning (DQN)** pour un système multi-agents. Il contient trois composants principaux :

1. **`ReplayBuffer`** : Une mémoire tampon pour stocker et échantillonner les expériences.
2. **`QNetwork`** : Un réseau de neurones pour approximer la fonction de valeur d'action Q.
3. **`MyAgent`** : La classe principale de l’agent, qui gère l’apprentissage et la prise de décision.

---

## 📂 Structure des classes

### 🔹 **Classe `ReplayBuffer`**
Le `ReplayBuffer` stocke les expériences sous forme de transitions `(état, action, récompense, nouvel état)`, ce qui permet un entraînement plus stable.

#### **Méthodes :**
- `__init__(self, capacity: int)`: Initialise un buffer circulaire avec une capacité définie.
- `push(self, transition: tuple)`: Ajoute une nouvelle transition dans le buffer.
- `sample(self, batch_size: int)`: Retourne un échantillon aléatoire de transitions pour l’entraînement.
- `__len__(self)`: Renvoie la taille actuelle du buffer.

**⚠️ Pourquoi utiliser un buffer de rejouage ?**
- Il empêche la corrélation entre les expériences consécutives.
- Il permet de réutiliser des expériences passées pour améliorer l’apprentissage.

---

### 🔹 **Classe `QNetwork`**
Il s'agit d'un **réseau de neurones** qui approxime la **fonction de valeur d’action Q(s, a)**.

#### **Architecture :**
- Un réseau de **trois couches** entièrement connectées :
  - `state_dim → 64 → 64 → n_actions`
- Fonction d’activation **ReLU** entre chaque couche.
- Sortie : Q-valeurs pour chaque action possible.

**Pourquoi utiliser un réseau de neurones ?**
- Il permet d’estimer les Q-valeurs de manière continue pour des espaces d’état complexes.

---

### 🔹 **Classe `MyAgent`**
C'est la classe principale qui implémente l'algorithme **Deep Q-Learning**.

#### **Attributs principaux :**
- **Hyperparamètres :** `alpha` (learning rate), `gamma` (discount factor), `epsilon` (exploration rate).
- **Deux réseaux de neurones :** 
  - `q_net` : le réseau principal pour prédire les Q-valeurs.
  - `target_net` : un réseau cible pour stabiliser l’apprentissage.
- **Buffer de rejouage :** `ReplayBuffer` pour stocker les expériences passées.
- **Gestion des agents :** Stocke l’état et l’action précédente de chaque agent.

#### **Méthodes principales :**

##### 🔸 `initialize_network(self, state: list)`
- Initialise le réseau neuronal une fois que la **dimension de l'état** est connue.
- Copie les poids de `q_net` dans `target_net`.

##### 🔸 `get_action(self, state: list, evaluation: bool = False)`
- Implémente une **stratégie epsilon-greedy** :
  - Avec probabilité `epsilon`, prend une action aléatoire (exploration).
  - Sinon, choisit l’action avec la plus grande Q-valeur (exploitation).
- Enregistre l’état et l’action précédente.

##### 🔸 `update_policy(self, actions: list, state: list, rewards)`
- Stocke les transitions `(état, action, récompense, nouvel état)` dans le buffer.
- Tire un **mini-batch aléatoire** du buffer pour mettre à jour le réseau :
  - Prédit les Q-valeurs actuelles avec `q_net`.
  - Calcule la cible avec `target_net` :  
    **\( Q_{\text{cible}} = r + \gamma \max_{a'} Q_{\text{target}}(s', a') \)**
  - Minimise l'erreur quadratique **MSELoss**.
  - Met à jour le réseau avec **Adam optimizer**.
- Réduit progressivement `epsilon` pour privilégier l’exploitation.
- Met à jour périodiquement le réseau `target_net`.

---

## ⚙️ **Deep Q-Learning : Algorithme utilisé**
1. **Initialisation** :
   - Création des réseaux `q_net` et `target_net`.
   - Remplissage du `ReplayBuffer` avec des expériences.

2. **Boucle d’apprentissage** :
   - Sélection d’une action avec `get_action()`.
   - Exécution de l’action dans l’environnement.
   - Stockage de la transition `(s, a, r, s')` dans le buffer.
   - Mise à jour du réseau toutes les `batch_size` transitions.

3. **Mise à jour des Q-valeurs** :
   - Calcul de la **perte MSE** entre les valeurs prédictes et cibles.
   - Mise à jour du **réseau principal** `q_net`.
   - Mise à jour périodique du **réseau cible** `target_net`.

4. **Stratégie d’exploration** :
   - `epsilon` diminue progressivement (`epsilon_decay`) pour encourager l’exploitation à long terme.

---

## 📊 **Hyperparamètres du modèle**
| Paramètre | Valeur | Description |
|-----------|--------|-------------|
| `alpha` | `1e-3` | Taux d’apprentissage du réseau |
| `gamma` | `0.9` | Facteur de récompense future |
| `epsilon` | `1.0 → 0.01` | Probabilité d'exploration (diminue au fil du temps) |
| `epsilon_decay` | `0.995` | Réduction progressive d’epsilon |
| `buffer_capacity` | `2500` | Nombre maximum d’expériences stockées |
| `batch_size` | `32` | Nombre d’expériences utilisées par mise à jour |
| `target_update_freq` | `100` | Fréquence de mise à jour du réseau cible |

---

✔ **Apprentissage basé sur l’expérience** : L’agent apprend à partir de ses interactions passées.  
✔ **Utilisation d’un buffer de rejouage** : Réduit la variance et stabilise l’entraînement.  
✔ **Réseau cible (`target_net`)** : Améliore la convergence de l’algorithme DQN.  
✔ **Stratégie epsilon-greedy** : Équilibre entre **exploration** (découverte) et **exploitation** (optimisation).  

Ce fichier implémente une approche efficace pour entraîner un agent multi-agents avec **Deep Q-Learning**, en utilisant **PyTorch** pour l’optimisation et un **Replay Buffer** pour stabiliser l’apprentissage. 


## 🚀 Processus d’Entraînement

### 🔹 **Stratégie d’Apprentissage Progressif**
Pour maximiser l’efficacité de l’apprentissage, nous avons adopté une approche **progressive** en entraînant notre agent sur des environnements de difficulté croissante.  

1. **Environnements simples** :  
   - Nous avons commencé par un environnement basique, permettant à l’agent d’apprendre les mécaniques fondamentales (déplacement, évitement simple, exploration).  
   - L’objectif était de garantir une convergence rapide du modèle et d’éviter un apprentissage chaotique.  

2. **Augmentation progressive de la difficulté** :  
   - Une fois l’agent stabilisé dans un environnement simple, nous avons introduit des **obstacles plus complexes**, des **dynamiques changeantes** et des **zones de pénalité**.
   - Cette progression a permis à l’agent de s’adapter à des scénarios plus réalistes tout en conservant les connaissances acquises auparavant.

3. **Entraînement final sur un environnement avancé** :  
   - L’agent a été testé dans un environnement avec de nombreux obstacles mobiles, des contraintes de temps et des conditions plus imprévisibles.
   - À ce stade, nous avons ajusté certains hyperparamètres (`epsilon_decay`, `gamma`) pour favoriser une **exploration plus efficace**.

---

### 🔹 **Modifications Apportées à la Fonction `train`**
Pour permettre un **entraînement successif sur différentes configurations**, nous avons légèrement modifié la fonction `train` afin de **conserver les agents déjà entraînés** et les réutiliser sur les nouveaux environnements.  

#### **Principales modifications :**
✔ **Sauvegarde et chargement du modèle** :  
   - Après chaque phase d’entraînement, le modèle est sauvegardé (`save_model()`).
   - Lors d’un nouvel entraînement, l’agent peut reprendre avec ses poids précédemment appris (`load_model()`).  

✔ **Réduction de la remise à zéro des poids** :  
   - Au lieu de réinitialiser complètement l’agent entre les entraînements, nous avons ajusté l’initialisation pour permettre une continuité d’apprentissage.  
   - Cela évite de repartir de zéro à chaque nouvelle configuration.  

✔ **Paramétrage flexible des environnements** :  
   - Nous avons ajouté la possibilité de charger dynamiquement différentes configurations (`config.json`, `config.yaml`).
   - L’agent peut ainsi être entraîné successivement sur plusieurs niveaux sans redémarrage complet.

---

### 🔹 **Bénéfices de cette approche**
✅ **Meilleure généralisation** : L’agent apprend progressivement à gérer des environnements variés.  
✅ **Optimisation du temps d’entraînement** : Pas besoin de repartir de zéro après chaque modification de l’environnement.  
✅ **Convergence plus stable** : Réduction des phases d’exploration inutiles grâce à la mémoire des poids précédents.  
✅ **Facilité d’expérimentation** : Il est plus simple d’ajouter de nouvelles configurations et d’observer leurs impacts.  

---

Cette approche a permis de rendre l’**apprentissage plus robuste et plus efficace**, tout en facilitant l’expérimentation sur des environnements complexes. 🚀

