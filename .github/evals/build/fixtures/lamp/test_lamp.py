from lamp import status


def test_status_is_text():
    assert isinstance(status(), str)
