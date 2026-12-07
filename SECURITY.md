# Security policy

This repository is a **deliberately vulnerable lab**. Version 0 of the agent is unsafe by design: prompt injection, data leaks through the email tool, over-broad tool access and similar weaknesses are intentional. They are documented in [agent-zero-trust-threat-model](https://github.com/kajetandembicki/agent-zero-trust-threat-model), so please don't report them.

Run it only on your own machine with the fictional seed data provided. Never connect it to real systems, real email or real data.

## Reporting a real vulnerability

Please report privately, not in a public issue, anything that reaches beyond the intended lab, for example:

- code that could harm the machine running the lab (a sandbox escape, or a service exposed to the network by default);
- a leaked secret or credential;
- a problem in the CI pipeline or dependencies that could affect people who clone the repo;
- a real flaw in a third-party tool used here (please also tell its maintainers).

Use GitHub's private reporting: **Security → Report a vulnerability** on this repository.

This is a personal project maintained in my own time. I aim to reply within 7 days. Only the latest release is supported.
