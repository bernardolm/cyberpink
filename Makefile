PORT ?= 2077
HOST_USER := $(shell id -u):$(shell id -g)
export PORT HOST_USER

URL := http://localhost:$(PORT)
TOOLS := docker compose run --rm --build tools

.DEFAULT_GOAL := help
.PHONY: help up down restart open logs ps shell test knowledge design backup clean

help: ## Lista os comandos
	@awk -F ':.*## ' '/^[a-z]+:.*## / { printf "  make %-10s %s\n", $$1, $$2 }' $(MAKEFILE_LIST)

up: data ## Constrói e inicia o app
	@docker compose up --build --detach --wait app
	@echo "Cyberpink em $(URL)"

down: ## Para o app; os personagens ficam em data/
	@docker compose down

restart: ## Reinicia sem reconstruir
	@docker compose restart app

open: up ## Inicia e abre no navegador
	@open $(URL) 2>/dev/null || xdg-open $(URL)

logs: ## Acompanha os logs
	@docker compose logs --follow --tail 100 app

ps: ## Mostra o estado
	@docker compose ps

shell: ## Abre um terminal no contêiner
	@docker compose exec app bash

test: ## Roda os testes
	@$(TOOLS) pytest

knowledge: ## Regenera a base de conhecimento e o catálogo do app
	@$(TOOLS) python docs/knowledge/generate.py

design: ## Regenera o design system, sem PDF e PNG
	@$(TOOLS) python docs/design-system/generate.py

backup: data ## Copia o banco para data/backup/
	@mkdir -p data/backup
	@docker compose run --rm --build app python -m sqlite3 data/cyberpink.db "VACUUM INTO 'data/backup/$(shell date +%Y-%m-%d-%H%M%S).db'"
	@ls -t data/backup/*.db | head -1

clean: ## Remove contêineres e imagens; mantém data/
	@docker compose --profile tools down --rmi local

data:
	@mkdir -p data
