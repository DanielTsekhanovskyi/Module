import pytest
import os
from main import read_data, sort_by_area, sort_by_population

@pytest.fixture
def sample_file(tmp_path):
    """Фікстура для створення тимчасового файлу з тестовими даними."""
    file_path = tmp_path / "test_data.txt"
    content = "Ukraine, 603628, 41000000\nGermany, 357022, 83000000\nFrance, 551695, 67000000"
    file_path.write_text(content, encoding='utf-8')
    return str(file_path)

@pytest.fixture
def parsed_data():
    """Фікстура, що повертає вже розпарсені дані."""
    return [
        {"country": "Ukraine", "area": 603628.0, "population": 41000000},
        {"country": "Germany", "area": 357022.0, "population": 83000000},
        {"country": "France", "area": 551695.0, "population": 67000000}
    ]

def test_read_data(sample_file):
    data = read_data(sample_file)
    assert len(data) == 3
    assert data[0]["country"] == "Ukraine"
    assert data[1]["area"] == 357022.0

@pytest.mark.parametrize("reverse, expected_first", [
    (False, "Germany"),  # Найменша площа
    (True, "Ukraine")    # Найбільша площа
])
def test_sort_by_area(parsed_data, reverse, expected_first):
    sorted_data = sort_by_area(parsed_data, reverse=reverse)
    assert sorted_data[0]["country"] == expected_first

@pytest.mark.parametrize("reverse, expected_first", [
    (False, "Ukraine"),  # Найменше населення
    (True, "Germany")    # Найбільше населення
])
def test_sort_by_population(parsed_data, reverse, expected_first):
    sorted_data = sort_by_population(parsed_data, reverse=reverse)
    assert sorted_data[0]["country"] == expected_first