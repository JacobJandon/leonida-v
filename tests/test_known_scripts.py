"""knownScripts: a script read by hand isn't blocked by the test place, only with its exact path and sha256 (2026-11-29)."""

from __future__ import annotations

import hashlib
import zipfile
from types import SimpleNamespace

import pytest

from leonida import quarantine as Q
from leonida.manifest import ManifestError, _mod_from, load_manifest

TEXT = b"@echo off\r\necho hi\r\n"
SHA = hashlib.sha256(TEXT).hexdigest()


def _mod(member="tools/x.bat", sha=SHA):
    return SimpleNamespace(known_scripts=({"member": member, "sha256": sha, "why": "read"},))


def _zip(path, *entries):
    with zipfile.ZipFile(path, "w") as zf:
        for name, data in entries:
            zf.writestr(name, data)
    return path


def test_only_the_exact_script_passes(tmp_path):
    z = _zip(tmp_path / "a.zip", ("tools/x.bat", TEXT), ("data/a.oiv", b"o"))
    flags, notes, _ = Q.inspect(z, _mod())
    assert flags == [] and any("read by hand" in n for n in notes)
    assert Q.inspect(z, None)[0] and Q.inspect(z, SimpleNamespace())[0]      # other mods: still blocked


@pytest.mark.parametrize("entries", [
    [("tools/x.bat", TEXT + b"del *\r\n")],                 # changed
    [("other/x.bat", TEXT)],                                # another place
    [("tools/x.bat", TEXT), ("tools/y.bat", TEXT)],         # a second script
    [("tools/x.bat", TEXT), ("tools/x.exe", TEXT)],         # a program
    [("tools/x.bat", TEXT), ("tools/X.BAT", b"other")],     # the same name twice, one changed
])
def test_anything_else_is_still_blocked(tmp_path, entries):
    assert Q.inspect(_zip(tmp_path / "a.zip", *entries), _mod())[0]


def test_a_big_script_is_not_read(tmp_path, monkeypatch):
    monkeypatch.setattr(Q, "KNOWN_SCRIPT_MAX", 4)
    assert Q.inspect(_zip(tmp_path / "a.zip", ("tools/x.bat", TEXT)), _mod())[0]


def test_an_old_flag_is_looked_at_again(tmp_path, monkeypatch):
    monkeypatch.setenv(Q.DEFENDER_ENV, "off")
    z = _zip(tmp_path / "a.zip", ("tools/x.bat", TEXT))
    tp = Q.TestPlace(tmp_path / "st", tmp_path)
    assert tp.ensure(z, SimpleNamespace()).status == Q.FLAGGED
    assert tp.ensure(z, SimpleNamespace()).status == Q.FLAGGED
    assert tp.ensure(z, _mod()).status != Q.FLAGGED


def _raw(**entry):
    e = {"member": "x.bat", "sha256": SHA, "why": "read", **entry}
    return {"id": "m", "order": 1, "tier": "core", "layer": "t", "name": "M", "page": "https://m.example/",
            "archive": ["m*"], "install": {"method": "guided", "steps": ["s"]}, "knownScripts": [e]}


def test_the_manifest_checks_the_entries():
    assert _mod_from(_raw()).known_scripts[0]["member"] == "x.bat"
    for bad in ({"member": "*.bat"}, {"member": "x.exe"}, {"sha256": "abc"}, {"why": " "}, {"extra": "1"}):
        with pytest.raises(ManifestError):
            _mod_from(_raw(**bad))


def test_lwe_names_its_one_script():
    (e,) = load_manifest().mod("lwe").known_scripts
    assert e["member"] == "z_OpenIV_Enhanced_Compatibility.bat"
    others = [m.id for m in load_manifest().mods.values() if m.known_scripts and m.id != "lwe"]
    assert others == []                                     # each new one is a decision of its own
