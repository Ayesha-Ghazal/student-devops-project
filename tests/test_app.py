import pytest

from app import create_app


@pytest.fixture
def client(tmp_path):
    return create_app(str(tmp_path / "test.db")).test_client()


def add(client):
    client.post("/add", data={"name": "Ali", "course": "DevOps"})


def test_add_and_view(client):
    add(client)
    assert b"Ali" in client.get("/").data


def test_update(client):
    add(client)
    client.post("/update/1", data={"name": "Sara", "course": "SE"})
    page = client.get("/").data
    assert b"Sara" in page and b"Ali" not in page


def test_delete(client):
    add(client)
    client.post("/delete/1")
    assert b"No students yet" in client.get("/").data
