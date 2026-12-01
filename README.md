# Poll System — User Service

Owns users and registration.
Companion service: https://github.com/Amir-Abu-Dula/poll-system-poll-service

Both services must run at the same time.

## Run

    pip install -r requirements.txt
    docker compose up -d
    uvicorn main:app --reload --port 8000

Endpoints: http://localhost:8000/docs

Database: MySQL on port 3306, `user_db`. The table is created automatically
from resources/db-migrations/init.sql on first start.

Creating a user and registering a user are two separate steps —
a new user starts with is_registered = false.
Deleting a user also deletes all of their answers in the Poll Service.