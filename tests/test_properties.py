from __future__ import annotations


def test_create_list_get_update_delete_property(client):
    payload = {
        "address": "1 Main Street",
        "area_m2": 180.5,
        "construction_year": 1988,
        "energy_class": "F",
        "annual_energy_consumption": 12000,
        "heating_type": "Gas boiler",
    }

    create_response = client.post("/api/v1/properties", json=payload)
    assert create_response.status_code == 201
    property_id = create_response.json()["id"]

    list_response = client.get("/api/v1/properties")
    assert list_response.status_code == 200
    assert len(list_response.json()) == 1

    get_response = client.get(f"/api/v1/properties/{property_id}")
    assert get_response.status_code == 200
    assert get_response.json()["address"] == "1 Main Street"

    update_response = client.put(
        f"/api/v1/properties/{property_id}",
        json={"area_m2": 190.0, "energy_class": "E"},
    )
    assert update_response.status_code == 200
    assert update_response.json()["area_m2"] == 190.0
    assert update_response.json()["energy_class"] == "E"

    delete_response = client.delete(f"/api/v1/properties/{property_id}")
    assert delete_response.status_code == 204

