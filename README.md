# 🗳️ Cloud Native Voting App

A real-time cloud native voting application built with microservices, Redis, and Docker.

## 🏛️ Architecture

Client → Voting Service (5002) → Redis → Results Service (5003)

## 🚀 Services

| Service | Port | Description |
|---|---|---|
| Voting Service | 5002 | Cast votes for programming languages |
| Results Service | 5003 | Live results with bar charts |
| Redis | 6379 | Real-time vote storage |

## 🌟 Features
- Real-time voting with instant feedback
- Live results dashboard — auto-refreshes every 3 seconds
- Redis for fast in-memory vote storage
- Beautiful dark themed UI
- Fully containerized with Docker Compose

## 🛠️ Tech Stack
- Python Flask
- Redis
- Docker + Docker Compose
- HTML/CSS

## ⚙️ Run
```bash
sudo docker compose up -d --build
# Vote at http://localhost:5002
# Results at http://localhost:5003
```

## 👤 Author
Prasad Sonar — [GitHub](https://github.com/prasad-sonar-code) | [LinkedIn](https://www.linkedin.com/in/prasad-sonar-ps454)
