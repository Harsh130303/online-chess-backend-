# ♟️ Two-Player Online Chess Backend

A real-time multiplayer chess backend built with FastAPI, providing APIs and WebSocket support for live two-player matches.

## 🚀 Features
- Real-time two-player gameplay via WebSockets  
- Game session management  
- Persistent storage of games and moves  
- Basic health check API  
- Clean, minimal backend architecture  

## 🧱 Tech Stack
- Backend: FastAPI (Python)  
- Database: SQLite (dev) / PostgreSQL (prod-ready)  
- ORM: SQLAlchemy  
- Realtime: WebSockets  

## ⚙️ Setup

```bash
git clone https://github.com/your-username/online-chess-backend.git
cd online-chess-backend

python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

pip install -r requirements.txt

cp .env.example .env

uvicorn main:app --reload
