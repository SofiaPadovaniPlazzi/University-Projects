# Deep Reinforcement Learning DQN

PyTorch implementation of a Deep Q-Network for Atari-style reinforcement learning environments.

## Highlights

- CNN-based Q-network for stacked game frames.
- Epsilon-greedy exploration with a linear schedule.
- Replay buffer using Stable-Baselines3 utilities.
- Target network updates for more stable learning.
- Configurable hyperparameters in `hyperparams.py`.

## Main Files

- `dqn.py`: training loop, environment wrappers, Q-network, replay buffer, and model saving.
- `hyperparams.py`: experiment configuration.

## Dependencies

Typical dependencies include `gym`, `torch`, `numpy`, and `stable-baselines3`.

