
import json, os, pathlib
def to_sarif(findings, repo_root='.'):
    runs=[{"tool":{"driver":{"name":"EPOCH+ 2038 Scanner","version":"1.0"}},"results":[]}]
    root=str(pathlib.Path(repo_root).resolve())
    for f in findings:
        file=str(pathlib.Path(f.get("file","")).resolve())
        runs[0]["results"].append({
            "ruleId": f.get("rule_id","rule"),
            "level": "error" if f.get("severity")=="high" else "warning",
            "message": {"text": f.get("hint","2038 risk")},
            "locations": [{"physicalLocation":{
                "artifactLocation":{"uri": os.path.relpath(file, root)},
                "region":{"startLine": f.get("line",1)}
            }}]
        })
    return {"$schema":"https://json.schemastore.org/sarif-2.1.0.json","version":"2.1.0","runs":runs}

if __name__=="__main__":
    data=json.load(open("out/report.json"))
    sarif=to_sarif(data.get("findings",[]))
    os.makedirs("out", exist_ok=True)
    json.dump(sarif, open("out/report.sarif","w"), indent=2)
    print("Wrote out/report.sarif")
