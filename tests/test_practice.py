import pytest

from orderlab.practice import heal


@pytest.fixture
def mk_log(tmp_path, content):
    path = tmp_path / "log.csv"
    path.write_text(content, encoding="utf-8")
    return path


@pytest.mark.parametrize(
    "curHp, amount, val, err",
    [
        (50, 51, 100, None),
        (0, 20, None, "Invalid Cur_HP"),
        (1, 1, 2, None),
        (40, -10, None, "Invalid Heal"),
    ],
)
def test_HP(curHp, amount, val, err):
    if val == None:
        with pytest.raises(ValueError, match=err):
            heal(100, curHp, amount)
    else:
        assert heal(100, curHp, amount) == val
