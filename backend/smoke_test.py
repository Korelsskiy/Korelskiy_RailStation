import requests

BASE_URL = "http://127.0.0.1:8000"


def main():
    print("1. Проверка корневого эндпоинта")
    response = requests.get(f"{BASE_URL}/", timeout=10)
    response.raise_for_status()
    print(response.json())

    print("2. Проверка списка карточек")
    response = requests.get(f"{BASE_URL}/api/trains", timeout=10)
    response.raise_for_status()
    cards = response.json()
    print(f"Найдено карточек: {len(cards)}")

    print("3. Проверка поиска по слову 'Самара'")
    response = requests.get(f"{BASE_URL}/api/trains", params={"search": "Самара"}, timeout=10)
    response.raise_for_status()
    print(response.json())


if __name__ == "__main__":
    main()
