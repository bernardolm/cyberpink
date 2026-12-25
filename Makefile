PORTA ?= 2077
USUARIO := $(shell id -u):$(shell id -g)
export PORTA USUARIO

URL := http://localhost:$(PORTA)
FERRAMENTAS := docker compose run --rm --build ferramentas

.DEFAULT_GOAL := help
.PHONY: help up down restart open logs ps shell test base design backup clean

help: ## Lista os comandos
	@awk -F ':.*## ' '/^[a-z]+:.*## / { printf "  make %-8s %s\n", $$1, $$2 }' $(MAKEFILE_LIST)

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
	@$(FERRAMENTAS) pytest

base: ## Regenera a base de conhecimento e o catálogo do app
	@$(FERRAMENTAS) python conhecimento/gerar.py

design: ## Regenera o design system, sem PDF e PNG
	@$(FERRAMENTAS) python design-system/gerar.py

backup: data ## Copia o banco para data/backup/
	@mkdir -p data/backup
	@docker compose run --rm --build app python -m sqlite3 data/cyberpink.db "VACUUM INTO 'data/backup/$(shell date +%Y-%m-%d-%H%M%S).db'"
	@ls -t data/backup/*.db | head -1

clean: ## Remove contêineres e imagens; mantém data/
	@docker compose --profile ferramentas down --rmi local

data:
	@mkdir -p data
