start:
	python3 scripts/generate_knowledge.py
	make stop
	docker compose up --build --detach
	make logs

stop:
	docker compose down

logs:
	docker compose logs --follow app

test:
	docker compose run --rm --build app pytest
