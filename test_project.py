import pytest
import config
from main import 정제, 읽기

설정 = config.DOMAINS["수면기록"]


def test_정상():
    행들 = [{"날짜": "2026-03-04",
            "구분": "밤잠", "시간": "8"}]

    남김, 버림 = 정제(행들, 설정)

    assert len(남김) == 1
    assert 남김[0][2] == 8

def test_빈칸():
    행들 = [{"날짜": "2026-03-04",
            "구분": "밤잠", "시간": ""}]

    남김, 버림 = 정제(행들, 설정)

    assert 남김 == []
    assert 버림["수치가 비어 있음"] == 1

def test_경계값():
    행들 = [
        {"날짜": "2026-03-04", "구분": "밤잠", "시간": "24"},
        {"날짜": "2026-03-05", "구분": "밤잠", "시간": "25"}
    ]

    남김, 버림 = 정제(행들, 설정)

    assert len(남김) == 1
    assert 남김[0][2] == 24
    assert 버림["범위 밖"] == 1

def test_수면시간():
    행들 = [{"날짜": "2026-03-03",
            "구분": "낮잠", "시간": "23:30~05:30"}]

    남김, 버림 = 정제(행들, 설정)

    assert len(남김) == 1
    assert 남김[0][2] == 6
    assert 버림["숫자가 아님"] == 0

def test_없는파일(tmp_path):
    with pytest.raises(FileNotFoundError):
        읽기(tmp_path / "없는파일.csv")