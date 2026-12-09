"""Experimental minimal reorder only. Does not add/remove/rebalance skills.
Repositions natural attack first in the three infant skill packs.
Unity/UI visual order not proven; requires in-game A/B test.
"""
from pathlib import Path
import re,xml.etree.ElementTree as ET,json,subprocess
p=Path(__file__).resolve().parents[1]
file=p/"DB"/"SkillPacks.xml"
raw=file.read_bytes()
old=raw.decode("utf-8-sig")
new=old
records=[]
for stage in ["CHILD_MERMAID","CHILD_WOLF","CHILD_ENT"]:
    tag="SKILL_PACK-FCP_"+stage
    species=stage.replace("CHILD_","")
    skill="SKILL-FCP_NATURAL_"+species
    pattern=re.compile(r"(?s)<"+re.escape(tag)+r">\s*.*?</"+re.escape(tag)+r">")
    matches=list(pattern.finditer(new))
    assert len(matches)==1,(tag,len(matches))
    block=matches[0].group()
    found=re.findall(r'(?m)^[ \t]*<GuarantedSkill Value="([^"]+)"\s*/>[ \t\r]*$',block)
    assert found and skill in found and found.count(skill)==1,(tag,found)
    if found[0]==skill:
        raise ValueError("Already reordered "+tag)
    # Keep same indentation and CRLF convention as the source file.
    lines=block.splitlines(keepends=True)
    ordered=[i for i,l in enumerate(lines) if "<GuarantedSkill " in l]
    skill_idx=next(i for i in ordered if f'Value="{skill}"' in lines[i])
    first=ordered[0]
    line=lines.pop(skill_idx)
    lines.insert(first,line)
    block_new="".join(lines)
    assert block_new.count(f'Value="{skill}"')==1
    new=new[:matches[0].start()]+block_new+new[matches[0].end():]
    records.append({"pack":tag,"before":found,"after":[skill]+[x for x in found if x!=skill]})
assert len(records)==3
root=ET.fromstring(new)
for row in records:
    element=root.find(row["pack"])
    after=[x.get("Value") for x in element.findall("GuarantedSkill")]
    assert after==row["after"],(after,row["after"])
    assert sorted(after)==sorted(row["before"])
    assert len(after)==len(row["before"])
    # No movement of SkillGroupFilters or RarityRange; preserve original values.
    old_elem=ET.fromstring(old).find(row["pack"])
    assert element.find("RarityRange").attrib==old_elem.find("RarityRange").attrib
    assert ET.tostring(element.find("SkillGroupFilters"))==ET.tostring(old_elem.find("SkillGroupFilters"))
# Restoring initial sequence produces byte-identical file: strict scope check.
restored=new
for record in records:
    tag=record["pack"]
    pattern=re.compile(r"(?s)<"+re.escape(tag)+r">\s*.*?</"+re.escape(tag)+r">")
    m=pattern.search(restored)
    lines=m.group().splitlines(keepends=True)
    idx=[i for i,l in enumerate(lines) if "<GuarantedSkill " in l]
    byname={re.search(r'Value="([^"]+)"',lines[i]).group(1):lines[i] for i in idx}
    for target,skill_name in zip(idx,record["before"]):
        lines[target]=byname[skill_name]
    restored=restored[:m.start()]+"".join(lines)+restored[m.end():]
assert restored==old,"Unexpected non-order changes!"
if file.read_bytes()!=raw:raise RuntimeError("Source edited concurrently")
bom=b"\xef\xbb\xbf" if raw.startswith(b"\xef\xbb\xbf") else b""
file.write_bytes(bom+new.encode("utf-8"))
audit=p/"docs"/"FCP_CHILD_NATURAL_ORDER_PILOT.json"
audit.parent.mkdir(parents=True,exist_ok=True)
audit.write_text(json.dumps({"status":"Experimental only, not installed in game","reason":"Native skills hidden on page three in QA","records":records,"mechanics_changed":False},ensure_ascii=False,indent=2),encoding="utf-8")
print(json.dumps(records,ensure_ascii=False,indent=2))
print("PASS: three packs reordered, all same skills and filters, no other XML content altered")
