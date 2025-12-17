API
===

.. autofunction:: searchmarket.app.app

Routes
------

* ``GET /health`` — status check.
* ``GET /api/v1/sources`` — registered review sources.
* ``POST /api/v1/services`` — register a service.
* ``POST /api/v1/reviews/aggregate`` — collect reviews.
* ``POST /api/v1/users/issue-id`` — issue MQTT client ID.
