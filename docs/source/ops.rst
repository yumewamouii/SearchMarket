Operations
==========

* Run ``scripts/bootstrap.sh`` on a workstation with Bash.
* Start the FastAPI app using ``uvicorn searchmarket.app:app --reload``.
* Validate logs with ``python scripts/validate_logs.py``.
* Send logs to ELK via ``scripts/run_filebeat.sh``.
