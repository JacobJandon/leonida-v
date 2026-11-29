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
