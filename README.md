# Autonomous Multi-Agent Drone Navigation via Deep Q-Learning

This repository contains a complete Reinforcement Learning (RL) framework designed to teach multiple drones how to autonomously navigate a semi-random grid environment. Drones must reach their dynamic objectives swiftly while successfully avoiding static walls and moving obstacles.

This project was awarded **1st Prize** at the Airbus Hackathon.

## 🌍 Framework Overview

The toolkit provides a custom `gymnasium` environment simulating a grid layout where multiple quadcopter agents evolve concurrently. The dynamic environment layout poses complex decision-making challenges, heavily relying on real-time sensory data.

### Project Structure
* `env.py` : Contains the custom Multi-Agent Gymnasium environment (`MazeEnv`), handling physics, structural generation, and LIDAR mapping.
* `agent.py` : Core Deep Q-Learning (DQN) implementation, featuring the neural network architecture and replay buffers.
* `simulate.py` : Orchestrates simulation episodes for both sequential training and deterministic evaluation.
* `config.json` : Handles hyperparameters for custom map configurations and training restrictions.

---

## 📚 Prerequisites & Installation

To install the necessary libraries and dependencies required to run the project, execute:

```bash
pip install -r requirements.txt
