import pytest

from test_3R.test_3R import addone, hello_world


@pytest.mark.parametrize(
    "test_input, expected",
    [
        ("testing", "Hello world!: testing"),
        ("123", "Hello world!: 123"),
    ],
)
def test_hello_world(test_input, expected):
    assert hello_world(test_input) == expected


@pytest.mark.parametrize(
    "n, expected",
    [
        (1, 2),
        (30, 31),
        (-2, -1),
    ],
)
def test_addone(n, expected):
    assert addone(n) == expected


def test_addone_rejects_non_int():
    with pytest.raises(TypeError, match="int"):
        addone("3")
