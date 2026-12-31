# Network Packet Validator (Лабораторна робота №10)

**Виконав:** Могильний Михайло Анатолійович, група СУ-51

## Опис проєкту

Проєкт містить Python-модуль `packet_validator.py` із лабораторної роботи №9 та набір автотестів `test_packet_validator.py` (Pytest).

Клас `NetworkPacketValidator` реалізує базову обробку мережевих пакетів:
- `validate_size(payload)` — перевіряє тип даних і розмір пакета відносно заданого ліміту;
- `get_packet_priority(packet_type)` — визначає пріоритет обробки (`CRITICAL`, `HIGH`, `LOW`);
- `calculate_checksum(payload)` — обчислює контрольну суму пакета за модулем 256.

## Запуск тестів

Щоб запустити автотести, виконайте в корені проєкту:

```bash
pytest -v
```
