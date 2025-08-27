

install:
	@poetry install --no-root
	@pip install pre-commit
	@pre-commit install


export-requirements:
	@poetry export --format requirements.txt --output requirements.txt --without-hashes

test: export-requirements
	@poetry install
	@pytest tests/unittests

integration_tests:
	@poetry run pytest tests/integration_test

lint:
	@pylint  --recursive=y --rcfile=pylint.conf .


run:
	@poetry run python start.py