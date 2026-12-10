# ADR-001: The agent lives in its own repo

Status: Accepted, 2026-12-10

## Context
Projects 2, 3 and 4 all run the Contoso helpdesk agent: Project 2 hosts it in Azure, Project 3 attacks it, and Project 4 changes its code (signed hand-offs, provenance tags). Project 3 reports attack success rates before and after controls, so every result must name the exact agent version it was measured on. The threat model describes v0 and must keep describing the same code after Project 4 changes it.

## Decision
We will keep the agent in its own repo, contoso-helpdesk-agent, released with semver tags (starting at v0.1.0) and matching container images. Every other repo pins a tag; agent-zero-trust-threat-model pins v0.1.0.

## Consequences
- Easier: Project 3 can rerun v0.1.0 against a later, guarded version and compare like with like, and the threat model always points at code that exists. For security, results stay reproducible and every finding names the version it applies to.
- Harder: the series grows to six repos, each with its own CI workflow, Dependabot config, SHA pins and ruleset to keep in step.
- Harder: `system/components.yaml` lives here, while the threats that use its IDs live in agent-zero-trust-threat-model, so changing an ID takes two coordinated pull requests (see ADR-004).

## Alternatives considered
- An `agent/` folder in agent-zero-trust-threat-model: one tag would version the threat model and the agent together, so a threat-model edit would create a new "agent version" with no code change, and Projects 2-4 would depend on the threat-model repo to get agent code.
- One monorepo for every project: one CI and one ruleset, but the agent's version would move with every project's commits, and no project could be read or published on its own.
