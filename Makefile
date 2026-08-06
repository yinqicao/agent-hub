.PHONY: up down api worker

up:
	docker compose -f infrastructure/compose/docker-compose.yml up --build

down:
	docker compose -f infrastructure/compose/docker-compose.yml down

api:
	cd apps/api && uvicorn app.main:app --reload

worker:
	cd apps/worker && python -m worker.main
