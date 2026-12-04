#!/usr/bin/env python3
import json, sys
from pathlib import Path
H=Path(__file__).resolve().parent
def main():
    f=[]
    cap1=json.loads((H/"cap1/report_combined.json").read_text())
    cap2=json.loads((H/"cap2/report_combined.json").read_text())
    arc=json.loads((H/"arc/e280_arc1_eval.json").read_text())
    claim=json.loads((H/"name/EVIDENCE.json").read_text())
    if cap1["pooled_rates"]["128"]["GROW"]!=1.0: f.append("cap1 128 growth")
    if cap1["pooled_rates"]["64"]["ADMIT"]!=1.0: f.append("cap1 64 admit")
    if cap2["pooled_rates"]["160"]["ADMIT"]!=1.0: f.append("cap2 160 admit")
    if cap2["verdict"]!="CAPACITY_SCALING_PARTIAL": f.append("cap2 verdict")
    if arc["test_exact_solved"]!=10: f.append("arc score")
    if claim["verdict"]!="AGI_RSI_SUPERORGANISM_NOT_SUPPORTED_BY_EVIDENCE": f.append("claim verdict")
    for d,txt in (("cap1","WITNESS.txt"),("cap2","WITNESS.txt"),("arc","WITNESS_ARC.txt")):
        s=(H/d/txt).read_text()
        if "PASS" not in s: f.append(f"{d} witness")
    mut=(H/"name/WITNESS_MUTANT.txt").read_text()
    if "FAIL" not in mut: f.append("name mutant witness")
    for d in ("cap1","cap2","arc","name"):
        if json.loads((H/d/"FALSEWORK.json").read_text())["grade"]!="REAL": f.append(f"{d} falsework")
    print(json.dumps({"cap1_growth128":cap1["pooled_rates"]["128"]["GROW"],"cap1_admit64":cap1["pooled_rates"]["64"]["ADMIT"],
                      "cap2_admit160":cap2["pooled_rates"]["160"]["ADMIT"],"cap2_verdict":cap2["verdict"],
                      "arc":"10/400","name":claim["verdict"],"fails":f},indent=1))
    print("PASS" if not f else "FAIL")
    return 0 if not f else 1
if __name__=="__main__": sys.exit(main())
