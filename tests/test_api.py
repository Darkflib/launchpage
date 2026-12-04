"""API compatibility checks for the FastAPI/Starlette security upgrades."""

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.settings import settings


@pytest.fixture
def client():
    with TestClient(app) as client:
        yield client


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


@pytest.mark.parametrize("path", ["/", "/favicons/favicon.ico", "/links", "/openapi.json"])
def test_dashboard_resources(client, path):
    assert client.get(path).status_code == 200


@pytest.mark.parametrize("on_date", ["2026-06-21", "2026-12-21"])
@pytest.mark.parametrize("lat,lon", [(51.5, -0.1), (69.6492, 18.9553)])
def test_astronomy(client, lat, lon, on_date):
    response = client.get("/astro", params={"lat": lat, "lon": lon, "date_str": on_date})
    assert response.status_code == 200
    data = response.json()
    assert data["sun"]["date"] == on_date
    assert 0 <= data["moon"]["illumination_fraction_est"] <= 1
    if lat > 69:
        assert data["sun"]["sunrise"] is None
        assert data["sun"]["sunset"] is None


@pytest.mark.parametrize("query", ["lat=91&lon=0", "lat=0&lon=181", "lon=0"])
def test_invalid_coordinates(client, query):
    assert client.get("/astro?" + query).status_code == 422


def test_invalid_date(client):
    assert client.get("/astro?lat=51.5&lon=0&date_str=invalid").status_code == 400


def test_weather_without_credentials(client, monkeypatch):
    monkeypatch.setattr(settings, "weatherapi_key", "")
    assert client.get("/weather?lat=51.5&lon=0").status_code == 503
