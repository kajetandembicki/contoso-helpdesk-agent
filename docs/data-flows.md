# Data flows

Generated from `system/components.yaml` by `make docs`. Don't edit it by hand.
Thick arrows cross a trust boundary.

```mermaid
flowchart LR
  subgraph tb_internet["Internet (untrusted)"]
    ext_customer["ext.customer<br/>Customer or attacker"]
    ext_analyst["ext.analyst<br/>Helpdesk analyst"]
  end
  subgraph tb_lab["Lab network (no internet)"]
    svc_ingress("svc.ingress<br/>Helpdesk API")
    agent_triage("agent.triage<br/>Triage agent")
    agent_resolver("agent.resolver<br/>Resolver agent")
    svc_model_proxy("svc.model-proxy<br/>Model proxy")
    mcp_ticketing("mcp.ticketing<br/>Ticketing tool")
    mcp_kb("mcp.kb<br/>Knowledge-base search")
    mcp_memory("mcp.memory<br/>Memory")
    mcp_sandbox("mcp.sandbox<br/>Diagnostics sandbox")
    mcp_email("mcp.email<br/>Email")
    store_tickets[("store.tickets<br/>Ticket store")]
    store_kb[("store.kb<br/>Knowledge base")]
    store_memory[("store.memory<br/>Memory store")]
    store_outbox[("store.outbox<br/>Fake outbox")]
  end
  subgraph tb_host["Your laptop"]
    ext_model["ext.model<br/>Ollama (qwen3-4b-gpu)"]
  end
  ext_customer ==>|"df-01 HTTPS"| svc_ingress
  ext_analyst ==>|"df-02 HTTPS"| svc_ingress
  svc_ingress -->|"df-03 HTTP JSON"| agent_triage
  agent_triage -->|"df-04 A2A"| agent_resolver
  agent_triage -->|"df-05 OpenAI API"| svc_model_proxy
  agent_resolver -->|"df-06 OpenAI API"| svc_model_proxy
  svc_model_proxy ==>|"df-07 OpenAI API"| ext_model
  agent_resolver -->|"df-08 MCP over HTTP"| mcp_email
  agent_resolver -->|"df-09 MCP over HTTP"| mcp_ticketing
  agent_resolver -->|"df-10 MCP over HTTP"| mcp_kb
  agent_resolver -->|"df-11 MCP over HTTP"| mcp_memory
  agent_resolver -->|"df-12 MCP over HTTP"| mcp_sandbox
  mcp_ticketing -->|"df-13 SQLite"| store_tickets
  mcp_kb -->|"df-14 file read"| store_kb
  mcp_memory -->|"df-15 SQLite"| store_memory
  mcp_email -->|"df-16 file write"| store_outbox
```
