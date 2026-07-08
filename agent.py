import numpy as np
import torch
import torch.nn as nn
import torch.optim as optim
import random

class ReplayBuffer:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.buffer = []
        self.pos = 0

    def push(self, transition: tuple):
        """Ajoute une transition (état, action, récompense, nouvel état) dans le buffer."""
        if len(self.buffer) < self.capacity:
            self.buffer.append(transition)
        else:
            self.buffer[self.pos] = transition
        self.pos = (self.pos + 1) % self.capacity

    def sample(self, batch_size: int):
        """Renvoie un échantillon aléatoire de transitions."""
        return random.sample(self.buffer, batch_size)

    def __len__(self):
        return len(self.buffer)

class QNetwork(nn.Module):
    def __init__(self, state_dim: int, n_actions: int):
        super(QNetwork, self).__init__()
        self.model = nn.Sequential(
            nn.Linear(state_dim, 64),
            nn.ReLU(),
            nn.Linear(64, 64),
            nn.ReLU(),
            nn.Linear(64, n_actions)
        )

    def forward(self, x):
        return self.model(x)

class MyAgent():
    def __init__(self,
                 num_agents: int,
                 alpha: float = 1e-3,
                 gamma: float = 0.9,
                 epsilon: float = 1.0,
                 epsilon_decay: float = 0.995,
                 epsilon_min: float = 0.01,
                 buffer_capacity: int = 2500,
                 batch_size: int = 32,
                 target_update_freq: int = 100):
        self.num_agents = num_agents
        self.alpha = alpha
        self.gamma = gamma
        self.epsilon = epsilon
        self.epsilon_decay = epsilon_decay
        self.epsilon_min = epsilon_min
        self.n_actions = 7

        self.state_dim = None
        self.q_net = None
        self.optimizer = None
        self.target_net = None
        self.target_update_freq = target_update_freq
        self.learn_step = 0

        # Initialisation du buffer de rejouage
        self.buffer_capacity = buffer_capacity
        self.batch_size = batch_size
        self.replay_buffer = ReplayBuffer(buffer_capacity)

        # Stockage de l'état et de l'action précédents pour chaque drone
        self.last_states = [None] * num_agents
        self.last_actions = [None] * num_agents

    def initialize_network(self, state: list):
        """
        Initialise le réseau de neurones et le réseau cible en fonction de la dimension d'état.
        On suppose que 'state' est une liste de vecteurs d'état.
        """
        self.state_dim = len(state[0])
        self.q_net = QNetwork(self.state_dim, self.n_actions)
        self.optimizer = optim.Adam(self.q_net.parameters(), lr=self.alpha)
        # Création du réseau cible et synchronisation initiale avec le q_net
        self.target_net = QNetwork(self.state_dim, self.n_actions)
        self.target_net.load_state_dict(self.q_net.state_dict())
        self.target_net.eval()

    def get_action(self, state: list, evaluation: bool = False):
        """
        Pour chaque drone, sélectionne une action selon une stratégie epsilon-greedy.
        En mode évaluation, on choisit l'action avec la Q-valeur maximale.
        """
        if self.q_net is None:
            self.initialize_network(state)
        actions = []
        for i, s in enumerate(state):
            s_tensor = torch.tensor(s, dtype=torch.float32).unsqueeze(0)  # forme : (1, state_dim)
            q_values = self.q_net(s_tensor)
            if evaluation or np.random.rand() > self.epsilon:
                action = int(torch.argmax(q_values, dim=1).item())
            else:
                action = int(np.random.randint(0, self.n_actions))
            actions.append(action)
            # Stocker l'état et l'action pour constituer la transition ultérieure
            self.last_states[i] = s
            self.last_actions[i] = action
        return actions

    def update_policy(self, actions: list, state: list, rewards):
        """
        Stocke les transitions dans le buffer de rejouage puis met à jour le réseau à partir d'un mini-batch échantillonné.
        La mise à jour suit la règle du Deep Q‑Learning :
            loss = (Q(s,a) - (r + gamma * max_a' Q_target(s', a')))^2
        Après chaque mise à jour, epsilon décroît et le réseau cible est mis à jour périodiquement.
        """
        # Enregistrer chaque transition (état précédent, action, récompense, nouvel état) dans le buffer
        for i, s_next in enumerate(state):
            if self.last_states[i] is None:
                continue
            transition = (self.last_states[i], self.last_actions[i], rewards[i], s_next)
            self.replay_buffer.push(transition)
            self.last_states[i] = s_next

        # On ne met à jour le réseau que si le buffer contient suffisamment d'échantillons
        if len(self.replay_buffer) < self.batch_size:
            self.epsilon = max(self.epsilon * self.epsilon_decay, self.epsilon_min)
            return

        # Échantillonnage d'un mini-batch depuis le buffer de rejouage
        batch = self.replay_buffer.sample(self.batch_size)
        states_batch, actions_batch, rewards_batch, next_states_batch = zip(*batch)

        # Conversion des listes en numpy arrays avant de créer des tenseurs
        states_batch = torch.tensor(np.array(states_batch), dtype=torch.float32)
        actions_batch = torch.tensor(np.array(actions_batch), dtype=torch.int64).unsqueeze(1)
        rewards_batch = torch.tensor(np.array(rewards_batch), dtype=torch.float32).unsqueeze(1)
        next_states_batch = torch.tensor(np.array(next_states_batch), dtype=torch.float32)

        # Calcul des Q-valeurs actuelles pour les états du mini-batch
        q_values = self.q_net(states_batch).gather(1, actions_batch)
        # Calcul de la valeur cible à l'aide du réseau cible
        with torch.no_grad():
            max_next_q_values = self.target_net(next_states_batch).max(1)[0].unsqueeze(1)
            target = rewards_batch + self.gamma * max_next_q_values

        # Calcul de la loss (MSE) et mise à jour du réseau
        loss = nn.MSELoss()(q_values, target)
        self.optimizer.zero_grad()
        loss.backward()
        self.optimizer.step()

        # Décroissance d'epsilon
        self.epsilon = max(self.epsilon * self.epsilon_decay, self.epsilon_min)
        self.learn_step += 1

        # Mise à jour périodique du réseau cible
        if self.learn_step % self.target_update_freq == 0:
            self.target_net.load_state_dict(self.q_net.state_dict())