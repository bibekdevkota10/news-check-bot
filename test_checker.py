import sqlite3

import checker


def test_clean_removes_private_details():
    out = checker.clean("Call +977 9812345678 @ram a@b.com https://x.co now")
    assert out == "Call now"


def test_no_result_is_not_verified():
    assert checker.format_reply([]).startswith("Not verified")


def test_result_shows_rating_and_link():
    claims = [{"text": "X", "claimReview": [{"textualRating": "False", "url": "u"}]}]
    out = checker.format_reply(claims)
    assert "False" in out and "u" in out


def test_save_for_review(tmp_path):
    path = tmp_path / "r.db"
    checker.save_for_review("claim", path)
    assert sqlite3.connect(path).execute("SELECT claim FROM review").fetchone() == ("claim",)
