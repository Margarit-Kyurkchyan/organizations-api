from tests.test_data import seed_minimal


def test_get_org_by_id(client, db_session, api_headers):
    ctx = seed_minimal(db_session)
    o1 = ctx["orgs"]["o1"]
    r = client.get(f"/organizations/{o1.id}", headers=api_headers)
    assert r.status_code == 200
    data = r.json()
    assert data["name"] == "ООО Рога и Копыта"
    assert data["building"]["address"]
    assert len(data["phones"]) >= 1
    assert len(data["activities"]) >= 1

def test_within_rectangle(client, db_session, api_headers):
    # rectangle that contains both b1 and b2
    seed_minimal(db_session)
    r = client.get(
        "/organizations/within",
        headers=api_headers,
        params={"min_lat": 55.70, "max_lat": 55.80, "min_lon": 37.60, "max_lon": 37.63},
    )
    assert r.status_code == 200
    names = sorted([o["name"] for o in r.json()])
    # all three are in those two buildings
    assert names == sorted(["ООО Рога и Копыта", "ИП Молочная Река", "АвтоМир"])

