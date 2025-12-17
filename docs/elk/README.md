# ELK integration guide

1. Скачайте Elasticsearch, Kibana и Logstash с официального сайта Elastic или используйте Docker.
2. Запустите Elasticsearch на `localhost:9200` и Kibana на `localhost:5601`.
3. Убедитесь, что приложение FastAPI (`uvicorn searchmarket.app:app --reload`) пишет логи в `logs/searchmarket.log`.
4. Настройте Filebeat (см. `filebeat/filebeat.yml`) и запустите `scripts/run_filebeat.sh`.
5. В Kibana создайте index pattern `searchmarket*` и проверьте входящие сообщения.
6. Для демонстрации отправьте запрос `POST /api/v1/reviews/aggregate` — лог появляется в Kibana после того, как Filebeat считает новую строку.
