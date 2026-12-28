import argparse
import json
from collections import Counter

parser = argparse.ArgumentParser(description="Count failed SSH logins by IP.")
parser.add_argument("log_file", help="Path to the authentication log")
parser.add_argument("--min-failures", type=int, default=1,
                    help="Minimum failures to display an IP")
parser.add_argument("--json-output", help="Path to save the JSON results")
args = parser.parse_args()

if args.min_failures < 1:
    parser.error("--min-failures must be at least 1")

failed_by_ip = Counter()

with open(args.log_file, encoding="utf-8") as log:
    for line in log:
        if "Failed password" not in line:
            continue

        _, _, source = line.partition(" from ")
        fields = source.split()
        if fields:
            failed_by_ip[fields[0]] += 1

matches = {
    ip: count
    for ip, count in failed_by_ip.most_common()
    if count >= args.min_failures
}

for ip, count in matches.items():
    print(f"{ip}: {count} failed attempts")

if args.json_output:
    with open(args.json_output, "w", encoding="utf-8") as output:
        json.dump(matches, output, indent=2)
        output.write("\n")
