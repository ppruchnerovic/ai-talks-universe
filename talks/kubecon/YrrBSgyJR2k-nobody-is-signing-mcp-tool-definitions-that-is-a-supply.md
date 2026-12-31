---
id: YrrBSgyJR2k
title: "Nobody Is Signing MCP Tool Definitions. That Is a Supply Chain Problem - Nikunj Doshi, Atos Syntel"
slug: nobody-is-signing-mcp-tool-definitions-that-is-a-supply
conference: kubecon
conference_name: "KubeCon + CloudNativeCon"
category: "General software conferences"
edition: "Agentics Day 2026"
year: 2026
speakers: ["Nikunj Doshi"]
channel: "CNCF [Cloud Native Computing Foundation]"
duration_min: 11
published_at: 2026-11-20T01:43:28Z
video_id: YrrBSgyJR2k
url: https://www.youtube.com/watch?v=YrrBSgyJR2k
youtube_url: https://www.youtube.com/watch?v=YrrBSgyJR2k
tags: []
topics: ["Agents & orchestration", "Science, healthcare & applied ML"]
transcript: false
---

# Nobody Is Signing MCP Tool Definitions. That Is a Supply Chain Problem - Nikunj Doshi, Atos Syntel

**Nikunj Doshi**

`KubeCon + CloudNativeCon` · `Agentics Day 2026` · `2026` · `11 min`

[Watch the recording](https://www.youtube.com/watch?v=YrrBSgyJR2k) · [Conference site](https://www.cncf.io/kubecon-cloudnativecon-events/)

## Description

Connect with the cloud native community and explore CNCF events: https://kubecon.io

Nobody Is Signing MCP Tool Definitions. That Is a Supply Chain Problem - Nikunj Doshi, Atos Syntel

You probably sign your container images. You might sign your Helm charts. But if you are building agentic systems with Model Context Protocol today there is a good chance the tool definitions telling your agents which APIs to call and what actions to take are being shipped with no signing, no attestation, and no verification at runtime.
In this talk we will make the case that MCP tool definitions belong inside the same supply chain security model we apply to any other software artifact. We will demonstrate a working pattern using Cosign to sign MCP server manifests, Rekor to store the attestations, and an OPA policy to verify tool definition provenance before an agent is permitted to invoke anything. We will close with an honest look at where this pattern holds, where it breaks down, and what the CNCF community will need to build together to make agentic supply chain security something practitioners can rely on.
