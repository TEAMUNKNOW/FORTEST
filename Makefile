.PHONY: install run lint test docker-up docker-down
install:
	python -m pip install -r requirements.txt
run:
	python -m Powers
lint:
	python -m compileall Powers
test:
	python -m compileall Powers
docker-up:
	docker compose up --build -d
docker-down:
	docker compose down
