"""Draw the data-flow diagram from system/components.yaml.

Usage: python tools/diagram.py system/components.yaml docs/data-flows.md
"""

import sys
from pathlib import Path

import yaml

FIELDS = {
    "zone": {"id", "name"},
    "component": {"id", "name", "kind", "zone", "description"},
    "flow": {"id", "from", "to", "protocol", "data"},
}
REQUIRED = {
    "zone": {"id", "name"},
    "component": {"id", "name", "kind", "zone"},
    "flow": {"id", "from", "to", "protocol", "data"},
}
SHAPES = {"external": ('["', '"]'), "process": ('("', '")'), "store": ('[("', '")]')}


def mermaid_id(text):
    return text.replace(".", "_").replace("-", "_")


def safe(text):
    return str(text).replace('"', "#quot;")


def check_fields(kind, item, errors):
    """Report missing and unknown keys in one zone, component or flow."""
    name = item.get("id", "?")
    for key in sorted(REQUIRED[kind] - item.keys()):
        errors.append(f"{kind} {name}: missing '{key}'")
    for key in sorted(item.keys() - FIELDS[kind]):
        errors.append(f"{kind} {name}: unknown key '{key}'")


def check(model):
    """Return a list of every problem in the file; an empty list means it's valid."""
    if not isinstance(model, dict):
        return ["the file is empty or isn't a YAML mapping"]
    if model.get("schema_version") != 1:
        return ["schema_version must be 1"]
    errors = []
    zone_ids = set()
    for zone in model.get("zones", []):
        check_fields("zone", zone, errors)
        if zone.get("id") in zone_ids:
            errors.append(f"zone {zone['id']}: duplicate ID")
        zone_ids.add(zone.get("id"))
    component_ids = set()
    for comp in model.get("components", []):
        check_fields("component", comp, errors)
        if comp.get("id") in component_ids:
            errors.append(f"component {comp['id']}: duplicate ID")
        component_ids.add(comp.get("id"))
        if comp.get("kind") not in SHAPES:
            errors.append(f"component {comp.get('id')}: kind must be external, process or store")
        if comp.get("zone") not in zone_ids:
            errors.append(f"component {comp.get('id')}: unknown zone '{comp.get('zone')}'")
    flow_ids = set()
    for flow in model.get("flows", []):
        check_fields("flow", flow, errors)
        if flow.get("id") in flow_ids:
            errors.append(f"flow {flow['id']}: duplicate ID")
        flow_ids.add(flow.get("id"))
        for end in ("from", "to"):
            if flow.get(end) not in component_ids:
                errors.append(f"flow {flow.get('id')}: unknown component '{flow.get(end)}'")
    return errors


def render(model):
    """Build the Mermaid flowchart text, in file order so the output never changes by itself."""
    zone_of = {comp["id"]: comp["zone"] for comp in model["components"]}
    lines = ["flowchart LR"]
    for zone in model["zones"]:
        lines.append(f'  subgraph {mermaid_id(zone["id"])}["{safe(zone["name"])}"]')
        for comp in model["components"]:
            if comp["zone"] == zone["id"]:
                start, end = SHAPES[comp["kind"]]
                text = safe(f"{comp['id']}<br/>{comp['name']}")
                lines.append(f"    {mermaid_id(comp['id'])}{start}{text}{end}")
        lines.append("  end")
    for flow in model["flows"]:
        crosses = zone_of[flow["from"]] != zone_of[flow["to"]]
        arrow = "==>" if crosses else "-->"
        text = safe(f"{flow['id']} {flow['protocol']}")
        lines.append(f'  {mermaid_id(flow["from"])} {arrow}|"{text}"| {mermaid_id(flow["to"])}')
    return "\n".join(lines) + "\n"


def main():
    if len(sys.argv) != 3:
        print("usage: python tools/diagram.py <components.yaml> <output.md>", file=sys.stderr)
        return 2
    source, target = Path(sys.argv[1]), Path(sys.argv[2])
    try:
        model = yaml.safe_load(source.read_text(encoding="utf-8"))
    except yaml.YAMLError as err:
        print(f"{source}: not valid YAML\n{err}", file=sys.stderr)
        return 1
    errors = check(model)
    if errors:
        for error in errors:
            print(f"{source}: {error}", file=sys.stderr)
        return 1
    page = (
        "# Data flows\n\n"
        f"Generated from `{source.as_posix()}` by `make docs`. Don't edit it by hand.\n"
        "Thick arrows cross a trust boundary.\n\n"
        "```mermaid\n" + render(model) + "```\n"
    )
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(page, encoding="utf-8")
    print(f"wrote {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
