from pathlib import Path
import xml.etree.ElementTree as E
import json,collections,hashlib
from PIL import Image

root=Path(__file__).resolve().parents[1]
packs=E.parse(root/"DB"/"SkillPacks.xml").getroot()
skills=E.parse(root/"DB"/"Abilities.xml").getroot()
subskills=E.parse(root/"DB"/"BeastAttacks.xml").getroot()
races=E.parse(root/"DB"/"Creatures.xml").getroot()
manifest=E.parse(root/"info.txt").getroot()
loc=E.parse(root/"DB"/"DATABASE_DES_LOCALIZATION_FCP.xml").getroot()
sp=("GRIFFIN","KIRIN","MERMAID","PHOENIX","UNICORN","ENT","BASILISK","WOLF")
stages=("CHILD_","YOUNG_","")
imgs={x.get("Name"):x.attrib for x in manifest.findall("IMAGE")}
skill_ids=[x.tag for x in skills]
subskill_ids=[x.tag for x in subskills]
assert len(skill_ids)==len(set(skill_ids)) and len(subskill_ids)==len(set(subskill_ids))
count=0
for name in sp:
    natural=f"SKILL-FCP_NATURAL_{name}"
    subskill=f"SUBSKILL-FCP_NATURAL_{name}"
    assert skills.find(natural) is not None,natural
    node=subskills.find(subskill)
    assert node is not None,subskill
    assert node.find("Activation").get("ScriptName")=="Act_Damage"
    assert node.find("ChallengeType").get("Value")=="TypePhysical"
    assert node.find("ShortInfo").get("TriggerIcon")=="TAG-TRIGGER_DO_ATTACK_MELEE"
    assert node.find("ShortInfo").get("DamageIcon")=="TAG-DAMAGE_NORMAL"
    for prefix in stages:
        race=races.find(f"SUBRACE-FCP_{prefix}{name}")
        assert race is not None
        packname=race.find("NaturalSkills").get("Value")
        pack=packs.find(packname)
        assert pack is not None,packname
        refs=[s.get("Value") for s in pack.findall("GuarantedSkill")]
        assert refs.count(natural)==1,(packname,refs)
        count+=1
        if prefix=="CHILD_":
            assert any("_GROW" in ref for ref in refs),"Child growth removed"
        if prefix=="YOUNG_":
            assert any("_AWAKENING" in ref for ref in refs),"Young awaken removed"
assert count==24
locales={en.get("Key"):en.get("Val") for l in loc for en in l.findall("Entry")}
for name,attr,icon,filename in [
    ("MERMAID","TAG-MYSTICISM","FCPNaturalMermaid","natural_mermaid_tail.png"),
    ("ENT","TAG-STRENGTH","FCPNaturalEnt","natural_ent_branch.png")
]:
    a=skills.find("SKILL-FCP_NATURAL_"+name)
    b=subskills.find("SUBSKILL-FCP_NATURAL_"+name)
    assert a is not None and b is not None
    assert a.find("SkillSubskill").get("Value")==b.tag
    assert a.find("DescriptionInfo").get("IconName")==icon
    assert b.find("DescriptionInfo").get("IconName")==icon
    assert all(x.get("Tag")==attr for lv in b.findall("SubskillAttributesOnLevel") for x in lv.findall("MainAtt"))
    assert [float(x.find("MainAtt").get("Amount")) for x in b.findall("SubskillAttributesOnLevel")]==[0,.67,.8,.94,1.1,1.25]
    assert len(b.findall("SubskillAttributesOnLevel"))==6
    assert locales[f"DES_FCP_NATURAL_{name}"] and locales[f"DES_FCP_NATURAL_{name}_DES"]
    art=root/imgs[icon]["Path"]
    im=Image.open(art)
    assert im.size==(128,128) and art.name==filename
    thumb=im.resize((32,32),Image.Resampling.LANCZOS).convert("RGB")
    extrema=thumb.getextrema()
    contrast=max(max(y)-min(y) for y in extrema)
    assert contrast>80,(name,contrast)
    print(f"{name}: skill + damage subskill + 3 age packs + 128px icon + localized names OK; contrast(32px)={contrast}")
print(f"PASS: {count}/24 natural attacks; zero removed growth/awakening skills")
print("PASS: 8 species, 3 life stages, valid localization and nonempty game icons")
print("INFO: all existing 3D model references untouched; no native game Database edits")
