# ADR-004: Stable IDs and schema-checked YAML for system and threat data

Status: Accepted, 2026-12-10

## Context
The same names are used across five projects and six repos. A component's ID labels its container, its diagram node, the element a threat applies to, the Kubernetes label and gateway policy subject in Project 4, and the log field that Sentinel (Project 2) and the detection rules (Project 3) read. Project 3's tests and Project 5's crosswalk refer to threats and controls by ID, and the site renders them. A renumbered threat or renamed component breaks all of these.

## Decision
We will:
- describe every process, store, data flow and trust boundary in `system/components.yaml` in contoso-helpdesk-agent, with stable IDs (`agent.resolver`, `mcp.email`, `df-07`, `tb-internet`);
- keep threats, controls and scenarios as YAML in agent-zero-trust-threat-model, checked against JSON Schemas in CI (`schema_version: 1`, additive changes only);
- never reuse an ID (T-001, C-001, S-01); retired items keep theirs;
- compute risk ratings (likelihood x impact, 1-5 each) and boundary crossings with scripts instead of typing them, so they can't disagree with the data they come from;
- generate the diagram from `components.yaml` with `make docs`.

## Consequences
- Easier: one source of names that the threat model, Project 3's scenarios, Project 5's mappings and the site all read by ID. Changes are reviewed as text diffs in pull requests, and the diagram can't drift from the description. For security, each threat can be traced to a component, a control, a test and a log field.
- Harder: renaming an ID touches files in both repos (two pull requests, see ADR-001).
- Harder: a schema change means updating every existing file; the additive-only rule keeps that rare.
- Harder: the validator and the diagram generator have to be written and maintained here, and CI only checks the files; someone still writes them.
- Harder: YAML has traps: unquoted `NO`, `on` and `1.10` are read as false, true and 1.1. Such values are quoted, and the schemas catch wrong types.

## Alternatives considered
- draw.io and Visio: good pictures, but no program can read the names inside a drawing, and drawings drift from the system.
- OWASP Threat Dragon and Microsoft Threat Modeling Tool: built for STRIDE, but the model lives in each tool's own file format, which Projects 3 and 5 and the site would have to parse.
- OWASP pytm: the closest to this idea (threat models as Python code), but it ties the data to pytm's classes and rules; plain YAML stays tool-neutral.
