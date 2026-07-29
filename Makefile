COMPOSE=docker compose

.PHONY: up down build logs ps test lint format typecheck shell clean

up:
	$(COMPOSE) up --build

down:
	$(COMPOSE) down

build:
	$(COMPOSE) build

logs:
	$(COMPOSE) logs -f backend

ps:
	$(COMPOSE) ps

test:
	$(COMPOSE) run --rm backend poetry run pytest -q

lint:
	$(COMPOSE) run --rm backend poetry run ruff check app tests

format:
	$(COMPOSE) run --rm backend poetry run ruff format app tests

typecheck:
	$(COMPOSE) run --rm backend poetry run mypy app

shell:
	$(COMPOSE) run --rm backend bash

clean:
	$(COMPOSE) down -v --remove-orphans
