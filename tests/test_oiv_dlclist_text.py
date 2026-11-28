"""An .oiv that adds its pack to dlclist.xml with <text><insert> (RealityV); any other <text> is still refused."""

from __future__ import annotations

import pytest

from leonida import rpf as R


def _oiv(tmp_path, body):
    tmp_path.joinpath("assembly.xml").write_text(
        '<package><metadata><name>X</name></metadata><content><archive path="update\\\\update.rpf" type="RPF7">'.replace("\\\\", "\\")
        + body + "</archive></content></package>", encoding="utf-8")
    return R.parse_oiv(tmp_path)


def test_a_dlclist_insert_is_the_same_edit_as_dlclist(tmp_path):
    w = _oiv(tmp_path, r'<text path="common\data\dlclist.xml"><insert where="Before" line="*&lt;/Paths&gt;*" condition="Mask">'
                       "\t&lt;Item&gt;dlcpacks:/RV_envlights/&lt;/Item&gt;</insert></text>".replace("\\t", " "))
    op = next(iter(w.archives.values())).ops[0]
    assert op["entry"] == R.DLCLIST and op["edits"] == [R.dlclist_edit("dlcpacks:/RV_envlights/")]


@pytest.mark.parametrize("body", [
    r'<text path="common\data\other.xml"><insert>&lt;Item&gt;dlcpacks:/a/&lt;/Item&gt;</insert></text>',
    r'<text path="common\data\dlclist.xml"><replace>&lt;Item&gt;dlcpacks:/a/&lt;/Item&gt;</replace></text>',
    r'<text path="common\data\dlclist.xml"><insert>&lt;Evil/&gt;</insert></text>',
])
def test_every_other_text_edit_is_refused(tmp_path, body):
    with pytest.raises(R.RpfError):
        _oiv(tmp_path, body)
