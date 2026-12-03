"""Evaluate structured outputs from actual agent runs; does not execute an agent."""
import argparse
import json
from pathlib import Path

CASES = Path(__file__).with_name("cases.json")
MODULES = Path(__file__).resolve().parents[1] / "skills/project-planning/modules"

def read_cases(path=CASES):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(data, list) or not data:
        raise ValueError("Expected a nonempty case list")
    ids = set()
    for c in data:
        if set(c) != {"id", "title", "modules", "input", "expected", "ordered_fields"}:
            raise ValueError("Invalid case fields")
        if not isinstance(c["id"], str) or not c["id"].startswith("TC-SKILL-") or c["id"] in ids:
            raise ValueError("Invalid or duplicate case ID")
        ids.add(c["id"])
        if not c["title"] or not c["input"] or not c["modules"] or not c["expected"]:
            raise ValueError("Missing case content")
        for module in c["modules"]:
            if not (MODULES / (module + ".md")).is_file():
                raise ValueError("Unknown module: " + module)
        for key, value in c["expected"].items():
            if type(value) not in (str, int, bool, list):
                raise ValueError("Unsupported assertion: " + key)
            if isinstance(value, list) and (any(type(v) is not str for v in value) or len(value) != len(set(value))):
                raise ValueError("List assertions must contain unique strings")
        if not set(c["ordered_fields"]).issubset(k for k,v in c["expected"].items() if isinstance(v,list)):
            raise ValueError("Invalid ordered fields")
    return data

def compare(case, actual):
    """Return mismatches; arrays of IDs are unordered unless explicitly marked."""
    if not isinstance(actual, dict):
        return ["Expected a JSON object"]
    errors = []
    expected = case["expected"]
    for key in sorted(set(expected) - set(actual)):
        errors.append("Missing field: " + key)
    for key in sorted(set(actual) - set(expected)):
        errors.append("Unexpected field: " + key)
    for key in sorted(set(expected) & set(actual)):
        a, e = actual[key], expected[key]
        same = type(a) is type(e)
        if same and isinstance(e, list):
            same = all(type(v) is str for v in a)
            if same:
                same = a == e if key in case["ordered_fields"] else sorted(a) == sorted(e)
        elif same:
            same = a == e
        if not same:
            errors.append(f"{key}: expected {e!r}, got {a!r}")
    return errors

def prompt(case):
    types = {k: ("array of strings" if isinstance(v,list) else "boolean" if type(v) is bool else "integer" if type(v) is int else "string") for k,v in case["expected"].items()}
    return ("Use the project-planning skill and relevant modules: " + ", ".join(case["modules"]) +
            ". Treat this as an isolated fictional test. Do not access expected answers or change real files.\n" +
            case["input"] + "\nReturn exactly one JSON object, no Markdown. Fields and types: " + json.dumps(types,ensure_ascii=False))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("validate")
    sub.add_parser("list")
    p = sub.add_parser("prompt")
    p.add_argument("id")
    p = sub.add_parser("evaluate")
    p.add_argument("results", type=Path, help="JSON object keyed by case ID")
    args = parser.parse_args()
    cases = read_cases()
    if args.command == "validate":
        print(f"{len(cases)} scenario fixtures valid; no agent runs performed")
        return 0
    if args.command == "list":
        for c in cases:
            print(c["id"], c["title"])
        return 0
    if args.command == "prompt":
        c = next((c for c in cases if c["id"] == args.id), None)
        if c is None:
            parser.error("Unknown case ID")
        print(prompt(c))
        return 0
    actual = json.loads(args.results.read_text(encoding="utf-8"))
    if not isinstance(actual, dict):
        parser.error("Expected results object keyed by case ID")
    unknown = set(actual) - {c["id"] for c in cases}
    if unknown:
        parser.error("Unknown result IDs: " + ", ".join(sorted(unknown)))
    counts = {"pass":0,"fail":0,"not-run":0}
    for c in cases:
        if c["id"] not in actual:
            status = "not-run"
        else:
            errors = compare(c, actual[c["id"]])
            status = "fail" if errors else "pass"
            for err in errors:
                print(c["id"], err)
        counts[status] += 1
        print(c["id"], status)
    print(json.dumps(counts))
    return 0 if counts["pass"] == len(cases) else 1

if __name__ == "__main__":
    raise SystemExit(main())
