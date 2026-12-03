import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_user():
    # Отправляем GET-запрос, чтобы получить пользователя с id = 1
    response = requests.get(f"{BASE_URL}/users/1")

    assert response.status_code == 200, f"Ожидали 200, а пришло {response.status_code}"

    data = response.json()

    # Проверяем структуру JSON и типы вложенных полей
    expected_keys = {"id", "name", "username", "email", "address", "phone", "website", "company"}
    assert expected_keys.issubset(data.keys()), "В ответе не хватает нужных полей"
    assert isinstance(data["id"], int)
    assert isinstance(data["address"], dict)
    assert isinstance(data["company"], dict)

    # Сверяем значения полей
    assert data["id"] == 1
    assert data["name"] == "Leanne Graham"
    assert data["username"] == "Bret"
    assert data["email"] == "Sincere@april.biz"


def test_create_user():
    # Данные нового пользователя для POST-запроса
    new_user = {
        "name": "Anna Smirnova",
        "username": "asmirnova",
        "email": "anna.smirnova@example.com",
        "phone": "+7-900-123-45-67",
        "website": "example.com",
    }

    response = requests.post(f"{BASE_URL}/users", json=new_user)

    # После создания сервер должен вернуть 201 Created
    assert response.status_code == 201, f"Ожидали 201, а пришло {response.status_code}"

    data = response.json()

    # Проверяем, что вернулся объект с присвоенным id и всеми нашими полями
    for key in ("id", "name", "username", "email", "phone", "website"):
        assert key in data, f"Поле {key} отсутствует в ответе"
    assert isinstance(data["id"], int)

    assert data["name"] == new_user["name"]
    assert data["username"] == new_user["username"]
    assert data["email"] == new_user["email"]
    assert data["id"] == 11


def test_update_user():
    # Обновленные данные для пользователя с id = 1
    updated_user = {
        "id": 1,
        "name": "Leanne Graham Updated",
        "username": "Bret",
        "email": "new.email@example.com",
        "phone": "1-770-736-8031",
        "website": "hildegard.org",
    }

    response = requests.put(f"{BASE_URL}/users/1", json=updated_user)

    assert response.status_code == 200, f"Ожидали 200, а пришло {response.status_code}"

    data = response.json()

    # Проверяем структуру и обновленные значения
    for key in ("id", "name", "username", "email", "phone", "website"):
        assert key in data, f"Поле {key} отсутствует в ответе"
    assert isinstance(data["id"], int)

    assert data["id"] == 1
    assert data["name"] == "Leanne Graham Updated"
    assert data["username"] == "Bret"
    assert data["email"] == "new.email@example.com"
