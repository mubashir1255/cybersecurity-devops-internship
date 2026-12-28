import json

import yaml

with open("failed-logins.json", encoding="utf-8") as source:
    report = json.load(source)

with open("failed-logins.yaml", "w", encoding="utf-8") as output:
    yaml.safe_dump(report, output)

with open("failed-logins.yaml", encoding="utf-8") as source:
    saved_report = yaml.safe_load(source)

print("YAML matches JSON:", saved_report == report)
