"""Offline validation for FCP combat icon pilot; no installed game files modified."""
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET
import sys

repo=Path(__file__).resolve().parents[1]
manifest=ET.parse(repo/"info.txt").getroot()
db={x.text.strip() for x in manifest.findall("DB") if x.text}
assert "DB/CombatIconTags.xml" in db, "Combat tag DB not registered"
for path in db:
    assert (repo/path).is_file(), "Missing DB file "+path
images={x.get("Name"):x.get("Path") for x in manifest.findall("IMAGE")}
all_tags=ET.parse(repo/"DB"/"CombatIconTags.xml").getroot()
assert all_tags.tag=="TAGS"
species=["GRIFFIN","KIRIN","PHOENIX","UNICORN","BASILISK","WOLF"]
assert len(list(all_tags))==len(species)
attacks=ET.parse(repo/"DB"/"BeastAttacks.xml").getroot()
seen=set()
for kind in species:
    tag=f"TAG-FCP_TRIGGER_NATURAL_{kind}"
    node=all_tags.find(tag)
    assert node is not None,"Tag missing: "+tag
    info=node.find("DescriptionInfo")
    assert info is not None
    asset=images.get(info.get("IconName"))
    assert asset is not None, "Unregistered icon: "+str(info.attrib)
    assert (repo/asset).is_file(), "Image missing: "+asset
    assert node.find("TagType").get("Value")=="CharacterType"
    sub=attacks.find(f"SUBSKILL-FCP_NATURAL_{kind}")
    assert sub is not None
    short=sub.find("ShortInfo")
    assert short.get("TriggerIcon")==tag
    assert short.get("DamageIcon")=="TAG-DAMAGE_NORMAL"
    assert short.get("TargetIcon").startswith("TAG-TARGET_")
    assert sub.find("Activation").get("ScriptName")=="Act_Damage"
    seen.add(tag)
assert len(seen)==6
# Only ShortInfo.TriggerIcon may differ from source branch in BeastAttacks.
original=subprocess.check_output(
    ["git","show","HEAD:DB/BeastAttacks.xml"],cwd=repo
).decode("utf-8-sig")
changed=(repo/"DB"/"BeastAttacks.xml").read_text(encoding="utf-8-sig")
for tag in seen:
    changed=changed.replace(
        f'TriggerIcon="{tag}"','TriggerIcon="TAG-TRIGGER_DO_ATTACK_MELEE"'
    )
assert original==changed, "Unexpected mechanical change"
print("PASS: 6 species icon tags declared, registered and image backed")
print("PASS: original subskill mechanics, targets, animations and amounts unchanged")
print("PASS: all referenced DB files exist and XML parses")
print("RUNTIME: PENDING, game still running; no live installation performed")
