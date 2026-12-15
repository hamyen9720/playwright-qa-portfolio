"""API tests against the public JSONPlaceholder demo API."""


def test_get_single_post(api):
    response = api.get("/posts/1")
    assert response.status == 200
    assert "application/json" in response.headers["content-type"]
    body = response.json()
    assert body["id"] == 1
    assert body["userId"] == 1
    assert {"userId", "id", "title", "body"} <= body.keys()


def test_list_posts_returns_100_items(api):
    response = api.get("/posts")
    assert response.status == 200
    assert len(response.json()) == 100


def test_filter_posts_by_user(api):
    response = api.get("/posts", params={"userId": 1})
    assert response.status == 200
    posts = response.json()
    assert len(posts) > 0
    assert all(post["userId"] == 1 for post in posts)


def test_create_post(api):
    payload = {"title": "qa practice", "body": "created by pytest", "userId": 1}
    response = api.post("/posts", data=payload)
    assert response.status == 201
    body = response.json()
    assert body["title"] == payload["title"]
    assert body["userId"] == payload["userId"]
    assert "id" in body


def test_update_post(api):
    payload = {"id": 1, "title": "updated title", "body": "updated", "userId": 1}
    response = api.put("/posts/1", data=payload)
    assert response.status == 200
    assert response.json()["title"] == "updated title"


def test_delete_post(api):
    response = api.delete("/posts/1")
    assert response.status == 200


def test_get_unknown_post_returns_404(api):
    response = api.get("/posts/99999")
    assert response.status == 404
