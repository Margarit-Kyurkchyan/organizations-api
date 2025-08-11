import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from app.models.building import Building
from tests.test_data import seed_minimal


def test_list_buildings(client, db_session, api_headers):
    seed_minimal(db_session)
    r = client.get("/buildings/", headers=api_headers)
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list) and len(data) >= 2
    assert {"id", "address", "latitude", "longitude"} <= set(data[0].keys())

def test_orgs_in_building(client, db_session, api_headers):
    ctx = seed_minimal(db_session)
    b1: Building = ctx["buildings"]["b1"]
    r = client.get(f"/buildings/{b1.id}/organizations", headers=api_headers)
    assert r.status_code == 200
    names = sorted([o["name"] for o in r.json()])
    assert names == sorted(["ИП Молочная Река", "АвтоМир"])

def test_orgs_in_building_404(client, db_session, api_headers):
    seed_minimal(db_session)
    r = client.get("/buildings/9999/organizations", headers=api_headers)
    assert r.status_code == 404
