from tests.test_data import seed_minimal


def test_search_orgs_by_name(client, db_session, api_headers):
    seed_minimal(db_session)
    r = client.get("/search/organizations", headers=api_headers, params={"name": "рога"})
    assert r.status_code == 200
    names = [o["name"] for o in r.json()]
    assert "ООО Рога и Копыта" in names

def test_search_by_activity_includes_descendants_by_default(client, db_session, api_headers):
    ctx = seed_minimal(db_session)
    food_id = ctx["activities"]["food"].id
    r = client.get(
        "/search/organizations/by-activity",
        headers=api_headers,
        params={"activity_id": food_id}  # include_descendants defaults True in this route
    )
    assert r.status_code == 200
    names = sorted([o["name"] for o in r.json()])
    assert names == sorted(["ООО Рога и Копыта", "ИП Молочная Река"])
