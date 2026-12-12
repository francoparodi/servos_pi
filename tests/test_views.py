import pytest


def test_index_shows_slider(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b'id="slider"' in response.data
    assert b'data-step="45"' in response.data


def test_set_angle_moves_servo(client, servo):
    response = client.post("/angle", data={"angle": "135"})
    assert response.status_code == 303
    assert servo.angle == 135
    assert b"Current angle: 135" in client.get("/").data


@pytest.mark.parametrize("data", [{}, {"angle": "abc"}, {"angle": "270"}])
def test_invalid_angle_is_rejected(client, servo, data):
    response = client.post("/angle", data=data, follow_redirects=True)
    assert response.status_code == 200
    assert b"Angle must be a number" in response.data
    assert servo.angle is None
