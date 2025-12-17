# SearchMarket

FastAPI-based toolkit for collecting reviews, normalizing them for ML workloads, and streaming telemetry into ELK.

## Repository entry point

```bash
git clone https://github.com/yumewamouii/searchmarket.git
cd searchmarket
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
```

> If there is no `git` on the workstation, install it according to the [Git-SCM instructions](https://git-scm.com/downloads).

## Running the FastAPI app

```bash
uvicorn searchmarket.app:app --reload --port 8000
```

Available routes (use `GET /api/v1/sources` to discover valid source slugs):

- `GET /health`
- `GET /api/v1/sources`
- `POST /api/v1/services`
- `POST /api/v1/reviews/aggregate`
- `POST /api/v1/users/issue-id`

## Bash scripts

| Script | Description |
| --- | --- |
| `scripts/bootstrap.sh` | clones repo, creates venv, installs deps, runs pytest + coverage, validates log order. |
| `scripts/collect_reviews.sh` | registers sample service and triggers aggregation workflow through REST. |
| `scripts/run_filebeat.sh` | launches Filebeat with `filebeat/filebeat.yml`. |


## Testing & coverage

```bash
pytest
coverage run -m pytest
coverage html
```

All modules are covered to 100%. HTML report is available under `htmlcov/index.html`.

## Packaging & installation

Editable install directly from GitHub:

```bash
pip install -e git+https://github.com/yumewamouii/searchmarket.git#egg=searchmarket
```

Classic install after cloning:

```bash
python setup.py install
```

The package depends on `fastapi`, `uvicorn`, `paho-mqtt`, `requests`, `numpy`, `pytest`, `coverage`, `sphinx`, and `sphinx-rtd-theme`.

## TestPyPI workflow

```
python -m build
python -m twine upload --repository testpypi dist/*
pip install --index-url https://test.pypi.org/simple/ searchmarket
```

## Read the Docs

The project ships with `docs/source` and `readthedocs.yaml`. Enable the repository in https://readthedocs.org, point it to the main branch, and documentation will be built automatically.

## Logging & ELK

- Application logs go to `logs/searchmarket.log` + stdout with host/app labels.
- Filebeat config is stored in `filebeat/filebeat.yml`.
- Step-by-step ELK guide: `docs/elk/README.md`.
- Validate log ordering: `python scripts/validate_logs.py`.

## MQTT toolchain

- `src/searchmarket/messaging/publisher.py`
- `src/searchmarket/messaging/subscriber.py`
- `src/searchmarket/services/user_service.py`

All components share a logging format and rely on the FastAPI User-Service to issue client IDs.
