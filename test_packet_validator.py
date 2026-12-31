"""
Лабораторна робота № 9 з дисципліни "Програмування на мові Python"
Тема роботи: Автоматизоване тестування ПЗ з використанням Pytest
Варіант: 4
Виконав: Могильний Михайло Анатолійович
Група: СУ-51
Форма навчання: денна
"""

import pytest

from packet_validator import NetworkPacketValidator


# =====================================================================
# Завдання 2.1. Базові тести


def test_basic_functionality():
    # створюємо валідатор з лімітом 50 символів
    val = NetworkPacketValidator(50)
    # 'A' = 65 'B' = 66 тому сума ASCII-кодів дорівнює 131
    check_sum = val.calculate_checksum("AB")
    assert check_sum == 131


# =====================================================================
# Завдання 2.2. Перевірка винятків


def test_invalid_type_raises_error():
    val = NetworkPacketValidator(10)
    # передаємо число замість рядка - помилка TypeError
    with pytest.raises(TypeError):
        val.validate_size(123)


def test_invalid_value_raises_error():
    val = NetworkPacketValidator(10)
    # рядок довший за ліміт (11 символів) - помилка ValueError
    with pytest.raises(ValueError):
        val.validate_size("ABCDEFGHIJK")


# =====================================================================
# Завдання 2.3. Параметризація


@pytest.mark.parametrize("input_value, expected_result", [
    ("ALARM", "CRITICAL"),
    ("COMMAND", "HIGH"),
    ("SENSOR_DATA", "LOW"),
])
def test_with_parametrize(input_value, expected_result):
    val = NetworkPacketValidator(50)
    # перевірка пріоритету для різних типів пакетів
    res = val.get_packet_priority(input_value)
    assert res == expected_result


# =====================================================================
# Завдання 2.4. Використання фікстур


@pytest.fixture
def validator_20():
    """Фікстура створює валідатор з лімітом 20 символів."""
    # створюємо валідатор з лімітом 20
    val = NetworkPacketValidator(20)
    return val


def test_scenario_1_with_fixture(validator_20):
    # нормальний пакет коротший за ліміт - виходить True
    res = validator_20.validate_size("HELLO")
    assert res is True


def test_scenario_2_with_fixture(validator_20):
    # порожній пакет - виходить помилка ValueError
    with pytest.raises(ValueError):
        validator_20.validate_size("")