"""Project local audit files onto shareable rule and score fields."""
import json
import sys
from pathlib import Path


def load(name):
    return json.loads((Path(sys.argv[1]) / (name + ".json")).read_text())


registry = load("rules")
report = {"standard": registry["standard_version"], "auditor": registry["auditor_version"],
          "rules": [{k: r[k] for k in ("id", "name", "lane", "severity")}
                    for r in registry["rules"]]}
for case, file in [("before", "report"), ("after", "after")]:
    data = load(file)
    assert data["auditor_version"] == report["auditor"]
    report[case] = {
        "decision": data["decision"], "score": data["score"], "raw": data["raw_score"],
        "caps": data["caps_applied"], "findings": len(data["findings"]),
        "dimensions": [{k: d[k] for k in ("name", "weight", "score", "weighted_points")}
                       for d in data["dimensions"]],
    }
print(json.dumps(report, indent=2))
