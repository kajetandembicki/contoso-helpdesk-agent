# ADR-002: Every hop is a network call

Status: Accepted, 2026-12-10

## Context
Later projects put controls on the paths between components. Project 2 moves components into Azure behind private endpoints. Project 4 adds an MCP policy gateway, per-agent identity, an egress allowlist, signed hand-offs and Kubernetes network policies (Cilium, default deny). All of these act on network paths. The lab runs on one laptop with 16 GB of RAM, about 7 GiB of it for Docker, and v0 is unsafe on purpose.

## Decision
One principle covers three connections. We will:
- run each MCP tool server in its own container and call it over Streamable HTTP (MCP spec 2026-07-28, Python SDK v2 pinned to `mcp>=2.3,<3`);
- hand cases from Triage to Resolver over A2A v1.0 (`a2a-sdk`), with unsigned Agent Cards in v0;
- call the model through the OpenAI-compatible Chat Completions API, with `base_url` from config (Ollama's `/v1` endpoint locally).

If the A2A SDK takes more than 2 hours to get working, the hand-off falls back to plain HTTP + JSON.

## Consequences
- Easier: every hop is a place for an identity check, a policy and a log line. The stateless MCP spec carries the method and tool name in HTTP headers, which a gateway can read. Project 2 changes config and one auth function, because Azure's v1 API takes the same `OpenAI()` client with an Entra token. Project 4 adds controls without rewriting the agent.
- Harder: more containers on a 16 GB laptop, and failures to debug across processes. Latency per hop should be small next to model generation (about 43 tokens/s locally); Phase 2 measures it.
- Harder: in v0 the hops are unauthenticated on purpose. Until Project 4 adds identity, only the `internal` lab network (no internet) and the model proxy as the single way out protect them.
- Harder: the OpenAI-compatible API can't pass Ollama's `num_gpu`, so the GPU setting lives in a custom model built from a Modelfile (`qwen3-4b-gpu`).

## Alternatives considered
- In-process tool calls: there is no network path between agent and tool, so nothing to segment and nowhere for a gateway.
- MCP over stdio: the tool runs as a child process of the agent, so it can't move to Azure on its own or sit behind a gateway or network policy.
- Plain HTTP + JSON for the hand-off: lost to A2A v1.0, whose signed Agent Cards make Project 4's signed hand-off a switch rather than a rewrite, and whose cards are a real spoofing surface (OWASP ASI07) to model. It stays as the fallback above.
