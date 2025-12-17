Architecture
===========

The project follows a layered structure:

* domain — entities, factories, repositories.
* services — orchestrators (aggregator, user-service, logging).
* api — FastAPI routers.
* messaging — publisher/subscriber helpers.

All modules are packaged under ``searchmarket`` for installation via ``setup.py``.
