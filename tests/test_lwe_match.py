"""The free 2022 LWE public release must not pass for the paid Enhanced build (2026-11-28)."""

from __future__ import annotations

from leonida.manifest import load_manifest
from leonida.members import member_problem


def test_the_2022_public_release_is_not_the_enhanced_build():
    lwe = load_manifest().mod("lwe")
    public = ["Lively World Expanison.oiv", "README - Installation Guide.html",
              "Optional Add-ons/1. Uninstaller/UNINSTALL - Lively World Expanison.oiv"]
    assert "must not have" in member_problem(lwe, public)
    assert member_problem(lwe, ["LWE Enhanced/LWE_LOW.oiv"]) is None
