# ADR-003: A hand-written agent loop, no framework

Status: Accepted, 2026-12-10

## Context
The threat model and Project 4 need to point at the exact places where the agent dispatches a tool call, hands a case to the other agent and writes to memory: most threats sit there, and Project 4's controls will wrap them. ADR-002 puts the hand-off over A2A between two containers. The model is a local 4B model that sometimes returns malformed tool calls. The portfolio is learning-first, so every line should be explainable in an interview.

## Decision
We will write the loop by hand: about 200 lines of Python in contoso-helpdesk-agent, using the OpenAI SDK for the model, the MCP SDK for tools and `a2a-sdk` for the hand-off, with no agent framework. Tool dispatch, hand-off and memory writes are one function each.

## Consequences
- Easier: each security-relevant step is visible code that the threat model can cite and Project 4 can wrap, with no framework internals in between.
- Harder: retries, malformed tool calls, context limits and tracing have to be built and maintained here.
- Harder: this project shows no framework experience on a CV.

## Alternatives considered
- LangGraph: makes the flow an explicit graph, but a hand-off is a jump between nodes in one graph run (`Command(goto=...)`), so it stays inside one process, which ADR-002 rules out. It would only run one agent's loop, with the A2A hand-off still written by hand.
- OpenAI Agents SDK: a hand-off is a tool call that passes control to another agent in the same run, so it is in-process too. Its tracing is on by default and exports to OpenAI's backend, which would have to be switched off in a lab with no internet.
- Microsoft Agent Framework (1.0 since April 2026): supports MCP and A2A, so it fits ADR-002 best and matches Project 2's Azure stack. It lost because the threat model would point at the framework's agent and workflow classes instead of code written for this project.

## When to revisit
If the loop grows past about 500 lines, or a later project needs durable, resumable workflows, a new ADR replaces this one. Microsoft Agent Framework is the first candidate.
