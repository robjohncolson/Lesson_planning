"""Sanity-check district_items.json (stdlib only). Exit 1 if any problem."""
import json
import os
import sys

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "district_items.json")


def check_item(topic, item, problems):
    label = "Topic %s Q%s" % (topic, item.get("q"))
    kind = item.get("type")
    choices = item.get("choices", {})
    slots = item.get("slots", [])

    if kind not in ("mc", "select_all", "cr"):
        problems.append("%s: bad type %r" % (label, kind))
        return

    if kind == "cr":
        if slots:
            problems.append("%s: cr item has slots %s" % (label, slots))
        return

    if not choices:
        problems.append("%s: %s item has no choices" % (label, kind))
    if not slots:
        problems.append("%s: %s item has no slots" % (label, kind))
    for letter in slots:
        if letter not in choices:
            problems.append("%s: slot %s is not a choice letter" % (label, letter))
    if kind == "mc" and len(slots) != 1:
        problems.append("%s: mc item needs exactly one slot, has %d" % (label, len(slots)))


def main():
    with open(PATH, encoding="utf-8") as f:
        data = json.load(f)

    problems = []
    for topic, body in data["topics"].items():
        items = body["items"]
        numbers = [item.get("q") for item in items]
        if numbers != list(range(1, len(items) + 1)):
            problems.append("Topic %s: q numbers are not 1..%d in order: %s" % (topic, len(items), numbers))
        for item in items:
            check_item(topic, item, problems)

    for problem in problems:
        print("PROBLEM:", problem)
    counts = ", ".join("Topic %s: %d" % (t, len(b["items"])) for t, b in data["topics"].items())
    print("%d problem(s). %s" % (len(problems), counts))
    sys.exit(1 if problems else 0)


main()
