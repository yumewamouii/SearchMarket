# Issues backlog

## #5 Log order validation
- **Type**: feature request
- **Author**: Ops team
- **Summary**: После выполнения bash-скриптов необходимо автоматически проверять порядок сообщений в общем файле логов.
- **Acceptance criteria**:
  - Используется валидатор `scripts/validate_logs.py`.
  - CI/скрипты падают, если последовательность User-Service → Publisher → Subscriber нарушена.
