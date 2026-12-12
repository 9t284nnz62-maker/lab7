def test_empty_users(client):
    response = client.get("/api/v1/users/")

    assert response.status_code == 200
    assert response.json() == []


def test_create_user(client):
    response = client.post(
        "/api/v1/users/",
        json={"name": "Anna", "age": 20, "male": False},
    )

    assert response.status_code == 201
    assert isinstance(response.json(), int)


def test_get_user(client):
    data = {"name": "Anna", "age": 20, "male": False}
    created = client.post("/api/v1/users/", json=data)
    assert created.status_code == 201
    user_id = created.json()

    response = client.get(f"/api/v1/users/{user_id}")

    assert response.status_code == 200
    assert response.json() == {"id": user_id, **data}


def test_missing_user(client):
    response = client.get("/api/v1/users/999")

    assert response.status_code == 404


def test_update_user(client):
    created = client.post(
        "/api/v1/users/",
        json={"name": "Anna", "age": 20, "male": False},
    )
    assert created.status_code == 201
    user_id = created.json()

    response = client.put(
        f"/api/v1/users/{user_id}",
        json={"age": 21},
    )

    assert response.status_code == 204
    updated = client.get(f"/api/v1/users/{user_id}")
    assert updated.status_code == 200
    assert updated.json()["age"] == 21


def test_delete_user(client):
    created = client.post(
        "/api/v1/users/",
        json={"name": "Anna", "age": 20, "male": False},
    )
    assert created.status_code == 201
    user_id = created.json()

    response = client.delete(
        "/api/v1/users", params={"user_id": user_id}
    )

    assert response.status_code == 204
    assert client.get(
        f"/api/v1/users/{user_id}"
    ).status_code == 404
