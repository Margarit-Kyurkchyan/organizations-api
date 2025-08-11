from tests.test_data import seed_minimal


def test_orgs_by_activity_exact_only(client, db_session, api_headers):
    ctx = seed_minimal(db_session)
    food_id = ctx["activities"]["food"].id
    r = client.get(f"/activities/{food_id}/organizations?include_descendants=false", headers=api_headers)
    assert r.status_code == 200
    assert r.json() == []

def test_orgs_by_activity_with_descendants(client, db_session, api_headers):
    ctx = seed_minimal(db_session)
    food_id = ctx["activities"]["food"].id
    r = client.get(f"/activities/{food_id}/organizations?include_descendants=true", headers=api_headers)
    assert r.status_code == 200
    names = sorted([o["name"] for o in r.json()])
    assert names == sorted(["ООО Рога и Копыта", "ИП Молочная Река"])
