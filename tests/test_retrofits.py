from __future__ import annotations


def test_create_and_list_retrofits(client):
    payload = {
        "name": "Triple-glazed windows",
        "description": "Better thermal windows",
        "cost": 7000,
        "energy_saving_percent": 12,
        "carbon_reduction_percent": 9,
    }

    create_response = client.post("/api/v1/retrofits", json=payload)
    assert create_response.status_code == 201
    retrofit_id = create_response.json()["id"]

    list_response = client.get("/api/v1/retrofits")
    assert list_response.status_code == 200
    assert len(list_response.json()) >= 1

    get_response = client.get(f"/api/v1/retrofits/{retrofit_id}")
    assert get_response.status_code == 200
    assert get_response.json()["name"] == "Triple-glazed windows"

