"""basic1_hyperframes.py(기본1 형식) 테스트. 사진·음성·글꼴 없이 설정 검사와 HTML 조립만 본다."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

TEMPLATES = Path(__file__).resolve().parents[1] / ".claude/skills/reels/templates"
spec = importlib.util.spec_from_file_location("basic1_hyperframes", TEMPLATES / "basic1_hyperframes.py")
b1 = importlib.util.module_from_spec(spec)
sys.modules["basic1_hyperframes"] = b1
spec.loader.exec_module(b1)

pytestmark = pytest.mark.unit


def scene(n: int, **extra) -> dict:
    return {"photo": f"assets/p{n}.jpg", "author": f"작가{n}", "lines": [f"{n}번 첫 줄", f"{n}번 둘째 줄"], **extra}


CFG = {
    "bar": "아이폰18",
    "title": "제목 <테스트>",
    "scenes": [
        scene(1),
        scene(2, pop={"text": "최대 40%", "at": 0.5}, split={"photo": "assets/q.jpg", "author": "작가Q"}),
        scene(3, contain=True),
    ],
    "recap": [{"photo": "assets/p1.jpg", "author": "작가1", "from": 0.2, "to": 0.8}],
}
TIMINGS = {"total": 9.0, "sections": [
    {"id": "s1", "start": 0.3, "end": 2.5},
    {"id": "s2", "start": 3.1, "end": 5.5},
    {"id": "s3", "start": 6.1, "end": 8.2},
]}


def test_boundaries_start_at_zero_and_end_after_last_line() -> None:
    assert b1.boundaries(TIMINGS, 3, cut_offset=-0.3) == [0.0, 2.8, 5.8, 8.7]


def test_boundaries_default_is_j_cut_after_next_line_starts() -> None:
    cuts = b1.boundaries(TIMINGS, 3)

    assert cuts == [0.0, 3.25, 6.25, 8.7]
    for cut, section in zip(cuts[1:], TIMINGS["sections"][1:]):
        assert 0.1 <= round(cut - section["start"], 3) <= 0.3


def test_boundaries_reject_offset_that_reorders_scenes() -> None:
    with pytest.raises(ValueError):
        b1.boundaries(TIMINGS, 3, cut_offset=5.0)


def test_reset_count_keeps_every_piece_at_most_three_seconds() -> None:
    assert b1.reset_count(2.9, 3.0) == 1
    assert b1.reset_count(3.0, 3.0) == 1
    assert b1.reset_count(3.2, 3.0) == 2
    assert b1.reset_count(6.5, 3.0) == 3


def test_resets_alternate_between_100_and_115_percent() -> None:
    tweens = b1.resets("#x", 1, 1.0, 4.0, every=3.0)

    assert len(tweens) == 2
    assert "scale: 1.0," in tweens[0] and ", 1.0);" in tweens[0]
    assert "scale: 1.15," in tweens[1] and ", 3.0);" in tweens[1]


def test_build_html_resets_long_single_photo_scene() -> None:
    timings = {"total": 9.0, "sections": [
        {"id": "s1", "start": 0.03, "end": 4.0},
        {"id": "s2", "start": 4.06, "end": 6.0},
        {"id": "s3", "start": 6.06, "end": 8.2},
    ]}
    page = b1.build_html(b1.check_config(CFG), b1.boundaries(timings, 3))

    assert page.count('tl.fromTo("#img1ph"') == 2


def test_boundaries_reject_scene_count_mismatch() -> None:
    with pytest.raises(ValueError):
        b1.boundaries(TIMINGS, 2)


def test_check_config_requires_two_caption_lines() -> None:
    bad = {**CFG, "scenes": [{**scene(1), "lines": ["한 줄만"]}]}
    with pytest.raises(ValueError):
        b1.check_config(bad)


def test_build_html_has_layout_ment_ad_and_escapes_title() -> None:
    page = b1.build_html(b1.check_config(CFG), b1.boundaries(TIMINGS, 3))
    assert "겅태상점으로 오세요" in page
    assert b1.AD_NOTE in page
    assert "제목 &lt;테스트&gt;" in page
    assert 'data-duration="8.7"' in page
    assert 'id="img2b"' in page  # 2장면 뒤 절반 사진
    assert 'id="hl2"' in page and "최대 40%" in page
    assert 'id="img3bg"' in page  # contain 장면은 흐린 배경
    assert 'id="rc1"' in page  # 마지막 장면 다시 보기


def test_build_html_can_drop_ad_note() -> None:
    page = b1.build_html(b1.check_config({**CFG, "ad_note": False}), b1.boundaries(TIMINGS, 3))
    assert b1.AD_NOTE not in page


# ── 자막 위치 바꾸기(--caption-shift, 2026-11-29) ──

LONG_TIMINGS = {"total": 14.0, "sections": [
    {"id": "s1", "start": 0.03, "end": 4.0},
    {"id": "s2", "start": 4.06, "end": 8.0},
    {"id": "s3", "start": 8.06, "end": 12.0},
]}
LONG_CFG = {"bar": "띠", "title": "제목", "scenes": [scene(1), scene(2), scene(3)]}


def test_change_kind_alternates_scale_and_caption_only_when_on() -> None:
    assert [b1.change_kind(k, True) for k in range(4)] == ["scale", "caption", "scale", "caption"]
    assert {b1.change_kind(k, False) for k in range(4)} == {"scale"}


def test_piece_states_change_exactly_one_thing_per_boundary() -> None:
    states = b1.piece_states(["scale", "caption", "scale", "caption"], allow_b=True)

    assert states == [(False, False), (True, False), (True, True), (False, True), (False, False)]
    for before, after in zip(states, states[1:]):
        assert (before[0] != after[0]) + (before[1] != after[1]) == 1


def test_piece_states_fall_back_to_scale_when_caption_b_would_cover_product() -> None:
    assert b1.piece_states(["caption"], allow_b=False) == [(False, False), (True, False)]


def test_caption_b_ok_uses_focus_and_manual_veto() -> None:
    assert b1.caption_b_ok({"focus": "50% 50%"})
    assert b1.caption_b_ok({})
    assert not b1.caption_b_ok({"focus": "50% 20%"})  # 제품이 사진 위쪽 → B가 가린다
    assert not b1.caption_b_ok({"focus": "50% 60%", "caption_b": False})


def test_caption_shift_off_keeps_single_caption_per_scene() -> None:
    page, plan = b1.build_page(b1.check_config(LONG_CFG), b1.boundaries(LONG_TIMINGS, 3))

    assert "capB" not in page.split("</style>")[1]
    assert {row["caption"] for row in plan} == {"A"}
    assert [row["zoom"] for row in plan if row["scene"] == 2] == [1.0, 1.15]


def test_caption_shift_on_alternates_zoom_and_caption_across_video() -> None:
    page, plan = b1.build_page(b1.check_config(LONG_CFG), b1.boundaries(LONG_TIMINGS, 3), caption_shift=True)

    by_scene = {i: [(r["zoom"], r["caption"]) for r in plan if r["scene"] == i] for i in (1, 2, 3)}
    assert by_scene[1] == [(1.0, "A"), (1.15, "A")]  # 첫 경계: 배율
    assert by_scene[2] == [(1.0, "A"), (1.0, "B")]  # 둘째 경계: 자막 위치만
    assert by_scene[3] == [(1.0, "A"), (1.15, "A")]
    body = page.split("</style>")[1]
    assert body.count('class="clip cap capB"') == 1
    assert 'id="cap2_1"' in body and 'id="capin2"' in body
    assert page.count('tl.fromTo("#img2ph"') == 1  # 배율이 그대로라 사진 움직임은 하나로 이어진다


def test_caption_segments_tile_the_scene_without_gaps() -> None:
    b = b1.boundaries(LONG_TIMINGS, 3)
    page = b1.build_html(b1.check_config(LONG_CFG), b, caption_shift=True)

    first = f'id="cap2" class="clip cap" data-start="{b[1]}" data-duration="'
    assert first in page
    dur1 = float(page.split(first)[1].split('"')[0])
    second_start = float(page.split('id="cap2_1" class="clip cap capB" data-start="')[1].split('"')[0])
    assert round(b[1] + dur1, 3) == second_start


def test_caption_shift_skips_b_for_photo_with_product_on_top() -> None:
    cfg = {**LONG_CFG, "scenes": [scene(1), scene(2, focus="50% 10%"), scene(3)]}
    _, plan = b1.build_page(b1.check_config(cfg), b1.boundaries(LONG_TIMINGS, 3), caption_shift=True)

    assert {r["caption"] for r in plan} == {"A"}
    assert [r["zoom"] for r in plan if r["scene"] == 2] == [1.0, 1.15]


def test_main_rejects_unknown_caption_shift_value() -> None:
    with pytest.raises(SystemExit):
        b1.main(["nowhere", "--caption-shift", "maybe"])
