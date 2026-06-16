from __future__ import annotations


def test_recommendations_follow_business_rules(client):
    property_response = client.post(
        "/api/v1/properties",
        json={
            "address": "42 Retrofit Ave",
            "area_m2": 200,
            "construction_year": 1990,
            "energy_class": "F",
            "annual_energy_consumption": 15000,
            "heating_type": "Gas boiler",
        },
    )
    assert property_response.status_code == 201
    property_id = property_response.json()["id"]

    response = client.post(f"/api/v1/recommendations/{property_id}")
    assert response.status_code == 200
    recommendations = response.json()

    recommended_names = {item["retrofit_name"] for item in recommendations}
    assert recommended_names == {
        "Wall insulation",
        "Heat pump",
        "Solar panels",
        "Double-glazed windows",
        "Roof insulation",
    }

    solar_panel = next(item for item in recommendations if item["retrofit_name"] == "Solar panels")
    assert solar_panel["estimated_energy_saved"] == 4500.0
    assert solar_panel["estimated_money_saved"] == 1125.0
    assert solar_panel["payback_years"] == 10.666666666666666

