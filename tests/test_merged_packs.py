"""Packs merged into another one (1.0.7): an old Plus or Max choice carries over to Showcase."""

from __future__ import annotations

import pytest

from leonida.packs import PackChoice, save_choice
from leonida.session import Session


@pytest.mark.parametrize("old, variant, want", [("core-plus", "ultra", "ultra"), ("core-plus", None, "performance"),
                                                ("max-rtx50", None, "performance")])
def test_an_old_choice_becomes_showcase(tmp_path, game, old, variant, want):
    save_choice(tmp_path / "st", "enhanced", PackChoice(old, None, variant))
    s = Session(tmp_path / "st", game_dir=str(game))
    c = s.pack_choice()
    assert (c.pack, c.variant, c.addons) == ("video-setup", want, None)
    assert {"immersivecombat", "enableallinteriors", "jasonhouse"} <= {m.id for m in s.mods()}


def test_an_old_profile_becomes_showcase(tmp_path, game):
    s = Session(tmp_path / "st", game_dir=str(game))
    s.config.profile = "core-plus"
    assert s.pack_choice().pack == "video-setup"


def test_showcase_one_road_and_one_traffic_mod():
    from leonida.manifest import load_manifest

    m = load_manifest()
    ids = {x.id for x in m.resolve_pack("video-setup")}
    assert {"trafficvfear", "laroads"} <= ids and not ids & {"allmpvehicles", "fh6roads"}
    both = m.resolve_pack("video-setup", addons=["roads", "showcase-lwe"])
    sel = {x.id for x in both}
    kept = {x.id for x in (y.for_selection(sel) for y in both) if not x.not_needed}
    assert "fh6roads" in kept and "laroads" not in kept      # ticking FH6 replaces the Los Angeles roads
    assert "lwe" in kept and "gtavremastered" not in kept
