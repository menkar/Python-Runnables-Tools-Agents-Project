<div align="center">

# 🏙️ MenkarAI with City Intelligence Agent

**Enterprise-grade AI city assistant powered by LangChain LCEL, Human-in-the-Loop governance, and live weather & news tools.**

<br/>

<img src="https://img.shields.io/badge/MenkarAI-City%20Intelligence-0369a1?style=for-the-badge" />
<img src="https://img.shields.io/badge/LangChain-LCEL-2563eb?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/Human--in--the--Loop-Governance-d97706?style=for-the-badge" />
<img src="https://img.shields.io/badge/Streamlit-Enterprise%20UI-0891b2?style=for-the-badge&logo=streamlit&logoColor=white" />
<img src="https://img.shields.io/badge/Mistral%20AI-Agent-6366f1?style=for-the-badge" />

<br/><br/>

<table>
<tr>
<td align="center" width="25%" bgcolor="#f0f9ff" style="border:1px solid #7dd3fc; padding:12px;">
<b style="color:#0369a1;">🌤️ Live Weather</b><br/>
<sub style="color:#475569;">OpenWeather · Indian cities</sub>
</td>
<td align="center" width="25%" bgcolor="#eef2ff" style="border:1px solid #c7d2fe; padding:12px;">
<b style="color:#6366f1;">📰 City News</b><br/>
<sub style="color:#475569;">Tavily Search · Headlines</sub>
</td>
<td align="center" width="25%" bgcolor="#ecfeff" style="border:1px solid #a5f3fc; padding:12px;">
<b style="color:#0891b2;">🔗 LCEL Runnables</b><br/>
<sub style="color:#475569;">Input → Agent → Reply</sub>
</td>
<td align="center" width="25%" bgcolor="#fffbeb" style="border:1px solid #fcd34d; padding:12px;">
<b style="color:#d97706;">🛡️ HITL Approval</b><br/>
<sub style="color:#475569;">Modal governance layer</sub>
</td>
</tr>
</table>

</div>

---

## 📋 Table of Contents

| | | |
|---|---|---|
| [Overview](#-overview) | [Design System & Colors](#-design-system--colors) | [Visual Flow Diagrams](#-visual-flow-diagrams) |
| [Screenshot Gallery](#-screenshot-gallery) | [End-to-End Usage Flow](#-end-to-end-usage-flow) | [Feature Usage Guide](#-feature-usage-guide) |
| [Architecture](#-architecture) | [City Intelligence](#-city-intelligence) | [HITL Governance](#-human-in-the-loop-governance) |
| [Agent & Tools](#-agent--tools) | [CLI Mode](#-cli-mode) | [Learning Modules](#-learning-modules) |
| [Project Structure](#-project-structure) | [Setup & Installation](#-setup--installation) | [Running the Application](#-running-the-application) |
| [Security & Best Practices](#-security--best-practices) | [Author](#-author) | |

---

## 🎯 Overview

**MenkarAI with City Intelligence Agent** is a full-stack LangChain project that combines:

| Capability | Description |
|-----------|-------------|
| **LCEL Runnables** | Composable `input_runnable \| agent_runnable` pipeline |
| **Autonomous Agent** | Mistral AI agent with tool calling |
| **Custom Tools** | Live weather (`get_weather`) and city news (`get_news`) |
| **Human-in-the-Loop** | Enterprise governance before external API calls |
| **Streamlit UI** | Single-workspace dashboard with modal approval & audit log |

> **Default city:** Nashik (configurable in sidebar). Quick Actions use the default city; free chat accepts **any city** you type.

---

## 🎨 Design System & Colors

MenkarAI uses a consistent **enterprise blue palette** across the UI and documentation.

<table>
<tr>
<td align="center" width="20%" bgcolor="#2563eb" style="color:#fff; padding:14px; border-radius:8px;"><b>Primary</b><br/><code>#2563eb</code><br/><sub>Buttons · Links</sub></td>
<td align="center" width="20%" bgcolor="#0ea5e9" style="color:#fff; padding:14px;"><b>Brand</b><br/><code>#0ea5e9</code><br/><sub>Headers · City</sub></td>
<td align="center" width="20%" bgcolor="#0369a1" style="color:#fff; padding:14px;"><b>Brand Dark</b><br/><code>#0369a1</code><br/><sub>Titles · Labels</sub></td>
<td align="center" width="20%" bgcolor="#6366f1" style="color:#fff; padding:14px;"><b>Violet</b><br/><code>#6366f1</code><br/><sub>News Tool</sub></td>
<td align="center" width="20%" bgcolor="#0891b2" style="color:#fff; padding:14px;"><b>Teal</b><br/><code>#0891b2</code><br/><sub>LCEL Chain</sub></td>
</tr>
<tr>
<td align="center" width="20%" bgcolor="#d97706" style="color:#fff; padding:14px;"><b>Warning</b><br/><code>#d97706</code><br/><sub>HITL · Alerts</sub></td>
<td align="center" width="20%" bgcolor="#059669" style="color:#fff; padding:14px;"><b>Success</b><br/><code>#059669</code><br/><sub>Ready · Approved</sub></td>
<td align="center" width="20%" bgcolor="#f0f9ff" style="color:#0369a1; padding:14px; border:1px solid #7dd3fc;"><b>City BG</b><br/><code>#f0f9ff</code><br/><sub>Default City</sub></td>
<td align="center" width="20%" bgcolor="#eff6ff" style="color:#2563eb; padding:14px; border:1px solid #bfdbfe;"><b>Info BG</b><br/><code>#eff6ff</code><br/><sub>Modal · Tips</sub></td>
<td align="center" width="20%" bgcolor="#fffbeb" style="color:#92400e; padding:14px; border:1px solid #fcd34d;"><b>Warning BG</b><br/><code>#fffbeb</code><br/><sub>Approval</sub></td>
</tr>
</table>

| UI Element | Color Role |
|-----------|-----------|
| Sidebar brand card | Brand light gradient (`#e0f2fe` → `#dbeafe`) |
| Default city pill | City background `#f0f9ff`, border `#7dd3fc` |
| Weather tool card | Top border brand `#0ea5e9` |
| News tool card | Top border violet `#6366f1` |
| LCEL card | Top border teal `#0891b2` |
| HITL card | Top border amber `#d97706` |
| Approve button | Primary `#2563eb` |
| Status Ready | Success green `#059669` |
| Status Processing | Warning amber `#d97706` |

---

## 📊 Visual Flow Diagrams

### 1. Complete End-to-End User Journey

```mermaid
sequenceDiagram
    autonumber
    actor User
    participant Chat as 💬 Chat / Quick Action
    participant UI as 🖥️ MenkarAI UI
    participant City as 🌍 City Engine
    participant Modal as 🛡️ Approval Modal
    participant LCEL as 🔗 LCEL Chain
    participant Agent as 🤖 Mistral Agent
    participant Tools as 🔧 Tools
    participant APIs as ☁️ External APIs
    participant Audit as 📋 Audit Log

    User->>Chat: Enter query or click Quick Action
    Chat->>UI: Queue incoming query
    UI->>City: detect_city_in_query()
    City-->>UI: Pune (or null → default Nashik)

    alt Approval Required
        UI->>Modal: Open centered modal
        Modal-->>User: Show query · tools · detected city
        User->>Modal: ✅ Approve & Run
        Modal->>Audit: Log approval granted
    else Auto-approve
        UI->>LCEL: Execute immediately
    end

    UI->>LCEL: enrich_query_for_agent()
    LCEL->>Agent: normalize → invoke
    Agent->>Tools: get_weather(Pune)
    Tools->>APIs: OpenWeather request
    APIs-->>Tools: Weather data
    Tools->>Audit: Log tool call + result
    Agent->>Tools: get_news(Pune)
    Tools->>APIs: Tavily search
    APIs-->>Tools: News headlines
    Tools->>Audit: Log tool call + result
    Agent-->>LCEL: Formatted bot reply
    LCEL-->>UI: Response payload
    UI-->>User: Display weather + news in chat
```

---

### 2. HITL Approval Gate Decision Tree

```mermaid
flowchart TD
    Start([User Submits Query]) --> Gate{Resolve Pending Gate}

    Gate -->|Confirm ON + Tools Required| CT["🟡 confirm_and_tools<br/>Combined Modal"]
    Gate -->|Confirm ON only| CQ["🔵 confirm_query<br/>Query Review Modal"]
    Gate -->|Tools Required only| AT["🟠 approve_tools<br/>Tool Approval Modal"]
    Gate -->|Both OFF| Auto["🟢 Auto-run<br/>No modal"]

    CT --> Modal["MenkarAI · Review & Approve<br/>Centered Dialog"]
    CQ --> Modal
    AT --> Modal

    Modal --> Decision{User Choice}
    Decision -->|✅ Approve & Run| Exec["Execute LCEL Chain"]
    Decision -->|❌ Cancel| Deny["Log denial · Clear pending"]

    Auto --> Exec
    Exec --> Response["Agent Response + Audit Log"]
    Deny --> Idle([Return to Ready State])

    style CT fill:#fffbeb,stroke:#d97706,color:#92400e
    style CQ fill:#eff6ff,stroke:#2563eb,color:#1e40af
    style AT fill:#fffbeb,stroke:#d97706,color:#92400e
    style Auto fill:#ecfdf5,stroke:#059669,color:#065f46
    style Modal fill:#eff6ff,stroke:#0ea5e9,color:#0369a1
    style Exec fill:#ecfeff,stroke:#0891b2,color:#0e7490
    style Response fill:#ecfdf5,stroke:#059669,color:#065f46
    style Deny fill:#fef2f2,stroke:#dc2626,color:#991b1b
```

| Gate Mode | Confirm Query | Tool Approval | Modal Type | Use Case |
|-----------|:---:|:---:|------------|----------|
| 🟡 **Full governance** | ON | Required | Combined | Maximum enterprise control |
| 🔵 **Query review** | ON | Auto | Query only | Review text before sending |
| 🟠 **Tool approval** | OFF | Required | Tools only | Approve API calls only |
| 🟢 **Automatic** | OFF | Auto | None | Fastest — dev / trusted env |

---

### 3. City Detection Pipeline

```mermaid
flowchart LR
    Q["📝 User Query<br/><i>Provide pune city weather...</i>"] --> P1

    subgraph Layer1["Layer 1 · Pattern Matching"]
        P1["pune city"]
        P2["weather in X"]
        P3["about X"]
        P4["X weather and news"]
        P5["Provide X city weather"]
    end

    P1 & P2 & P3 & P4 & P5 --> Norm["Normalize & Filter<br/>Stop words removed"]
    Norm --> Valid{Valid city?}

    Valid -->|Yes| Found["✅ Pune detected"]
    Valid -->|No| GZ

    subgraph Layer2["Layer 2 · Gazetteer"]
        GZ["50+ known locations<br/>word-boundary match"]
    end

    GZ -->|Match| Found
    GZ -->|No match| Default["📍 Fallback: Default City<br/>Nashik"]

    Found --> Modal["Shown in approval modal"]
    Found --> Agent["Passed to agent via<br/>enrich_query_for_agent()"]
    Default --> Agent

    style Q fill:#f0f9ff,stroke:#7dd3fc,color:#0369a1
    style Found fill:#ecfdf5,stroke:#059669,color:#065f46
    style Default fill:#eff6ff,stroke:#2563eb,color:#1e40af
    style Layer1 fill:#f8fafc,stroke:#e2e8f0
    style Layer2 fill:#f8fafc,stroke:#e2e8f0
```

---

### 4. LCEL Runnable Chain (Technical Flow)

```mermaid
flowchart LR
    Input["Raw User Text"] --> R1

    subgraph Chain["LCEL Pipe Chain"]
        R1["RunnableLambda<br/>normalize_user_input"]
        R2["RunnableLambda<br/>run_agent_with_approval"]
    end

    R1 -->|"user_text, messages"| R2

    subgraph AgentCore["LangChain Agent"]
        LLM["Mistral AI LLM"]
        MW["HITL Middleware"]
        TW["get_weather"]
        TN["get_news"]
    end

    R2 --> LLM
    LLM --> MW
    MW --> TW & TN

    TW --> OW["OpenWeather"]
    TN --> TV["Tavily"]

    R2 --> Output["{ user_text,<br/>agent_result,<br/>bot_reply }"]

    style Input fill:#eff6ff,stroke:#2563eb,color:#1e40af
    style R1 fill:#ecfeff,stroke:#0891b2,color:#0e7490
    style R2 fill:#ecfeff,stroke:#0891b2,color:#0e7490
    style LLM fill:#eef2ff,stroke:#6366f1,color:#4338ca
    style MW fill:#fffbeb,stroke:#d97706,color:#92400e
    style TW fill:#f0f9ff,stroke:#0ea5e9,color:#0369a1
    style TN fill:#eef2ff,stroke:#6366f1,color:#4338ca
    style Output fill:#ecfdf5,stroke:#059669,color:#065f46
```

---

### 5. UI Component Layout Map

```mermaid
flowchart TB
    subgraph Sidebar["⚙️ Sidebar — Control Panel"]
        S1["Default City Input"]
        S2["Active City Card 📍"]
        S3["Tool Approval Mode ▼"]
        S4["Confirm Query Toggle"]
        S5["Available Tools"]
        S6["API Status OK/Missing"]
        S7["Clear Conversation"]
    end

    subgraph Main["🖥️ Main Workspace"]
        M1["App Header + Badges"]
        M2["Status Bar · Ready/Processing"]
        M3["Metrics · Queries · Messages · Approved"]
        M4["Default City Banner"]
        M5["Tools Showcase · 4 Cards"]
        M6["Quick Actions · 4 Buttons"]
        M7["Conversation Panel"]
        M8["Activity & Audit Log"]
        M9["Chat Input Box"]
        M10["Author Footer"]
    end

    subgraph Overlay["🛡️ Modal Overlay"]
        O1["Review & Approve Dialog"]
    end

    S1 --> S2
    M6 -->|"Uses default city"| S2
    M9 -->|"Any city"| O1
    O1 --> M7
    M7 --- M8

    style Sidebar fill:#f0f9ff,stroke:#7dd3fc,color:#0369a1
    style Main fill:#f8fafc,stroke:#e2e8f0,color:#0f172a
    style Overlay fill:#fffbeb,stroke:#d97706,color:#92400e
```

---

### 6. Quick Actions vs Free Chat Paths

```mermaid
flowchart TD
    subgraph QA["⚡ Quick Actions Path"]
        QA1["Click Weather / News / Both / Capabilities"]
        QA2["Pre-filled query for<br/><b>Default City (Nashik)</b>"]
        QA3["Approval gate if configured"]
        QA4["Agent executes"]
    end

    subgraph FC["💬 Free Chat Path"]
        FC1["Type any query in chat box"]
        FC2["City detection engine runs"]
        FC3{"City found?"}
        FC4["Use detected city<br/><i>e.g. Pune</i>"]
        FC5["Use default city<br/><i>Nashik</i>"]
        FC6["Approval modal shows<br/>detected city preview"]
        FC7["Agent executes"]
    end

    QA1 --> QA2 --> QA3 --> QA4
    FC1 --> FC2 --> FC3
    FC3 -->|Yes| FC4 --> FC6 --> FC7
    FC3 -->|No| FC5 --> FC6 --> FC7

    style QA fill:#f0f9ff,stroke:#0ea5e9,color:#0369a1
    style FC fill:#eff6ff,stroke:#2563eb,color:#1e40af
    style FC4 fill:#ecfdf5,stroke:#059669,color:#065f46
    style FC5 fill:#fffbeb,stroke:#d97706,color:#92400e
```

---

## 🖼 Screenshot Gallery

<table>
<tr>
<td width="50%" align="center">
<img src="docs/screenshots/01-dashboard-overview.png" alt="Dashboard Overview" width="100%" /><br/>
<b style="color:#0369a1;">Figure 1 — Dashboard Overview</b><br/>
<sub>Metrics · Default City · Tools · Quick Actions · Chat</sub>
</td>
<td width="50%" align="center">
<img src="docs/screenshots/02-chat-query-input.png" alt="Chat Query Input" width="100%" /><br/>
<b style="color:#2563eb;">Figure 2 — Chat Query Input</b><br/>
<sub>Free-form query for any city (Pune example)</sub>
</td>
</tr>
<tr>
<td width="50%" align="center">
<img src="docs/screenshots/03-approval-modal.png" alt="Approval Modal" width="100%" /><br/>
<b style="color:#d97706;">Figure 3 — HITL Approval Modal</b><br/>
<sub>City detection · Tool preview · Approve / Cancel</sub>
</td>
<td width="50%" align="center">
<img src="docs/screenshots/04-agent-response-audit.png" alt="Agent Response" width="100%" /><br/>
<b style="color:#059669;">Figure 4 — Response & Audit Log</b><br/>
<sub>Weather + News for Pune · Full tool audit trail</sub>
</td>
</tr>
</table>

---

## 🔄 End-to-End Usage Flow

<table>
<tr>
<td width="25%" align="center" bgcolor="#f0f9ff" style="padding:16px; border:2px solid #7dd3fc;">
<b style="color:#0369a1; font-size:18px;">① Configure</b><br/><br/>
Set <b>Default City</b> in sidebar<br/>
Choose <b>Approval Mode</b><br/>
Toggle <b>Confirm Query</b><br/><br/>
<sub>→ See Figure 1</sub>
</td>
<td width="25%" align="center" bgcolor="#eff6ff" style="padding:16px; border:2px solid #bfdbfe;">
<b style="color:#2563eb; font-size:18px;">② Query</b><br/><br/>
Use <b>Quick Actions</b> for default city<br/>
OR type freely in <b>Chat</b><br/>
Any city accepted<br/><br/>
<sub>→ See Figure 2</sub>
</td>
<td width="25%" align="center" bgcolor="#fffbeb" style="padding:16px; border:2px solid #fcd34d;">
<b style="color:#d97706; font-size:18px;">③ Approve</b><br/><br/>
Modal opens instantly<br/>
Review query & tools<br/>
City detection shown<br/>
Click <b>Approve & Run</b><br/><br/>
<sub>→ See Figure 3</sub>
</td>
<td width="25%" align="center" bgcolor="#ecfdf5" style="padding:16px; border:2px solid #6ee7b7;">
<b style="color:#059669; font-size:18px;">④ Respond</b><br/><br/>
Agent calls tools<br/>
Weather + news returned<br/>
Audit log updated<br/>
Continue chatting<br/><br/>
<sub>→ See Figure 4</sub>
</td>
</tr>
</table>

---

## 📖 Feature Usage Guide

Every MenkarAI feature with **step-by-step usage** and **color-coded category**.

---

### 🎛 Sidebar — Control Panel

<table>
<tr>
<th width="22%" bgcolor="#f0f9ff" style="color:#0369a1;">Feature</th>
<th width="38%">What It Does</th>
<th width="40%" bgcolor="#f8fafc">How to Use</th>
</tr>
<tr>
<td bgcolor="#f0f9ff"><b>Default City</b></td>
<td>Sets city for Quick Actions only</td>
<td>1. Open sidebar → <b>Configuration</b><br/>2. Edit <b>Default City</b> field (default: Nashik)<br/>3. Active city card updates instantly</td>
</tr>
<tr>
<td bgcolor="#f0f9ff"><b>Active Default City Card</b></td>
<td>Visual confirmation of current default</td>
<td>Read the blue card showing 📍 city name. Quick Actions always use this city.</td>
</tr>
<tr>
<td bgcolor="#fffbeb"><b>Tool Approval Mode</b></td>
<td>Controls HITL before API calls</td>
<td>Dropdown → <b>Require approval before tool use</b> (governance) OR <b>Auto-approve all tools</b> (fast)</td>
</tr>
<tr>
<td bgcolor="#fffbeb"><b>Confirm before sending query</b></td>
<td>Review query in modal before agent runs</td>
<td>Toggle ON → every chat/quick action opens the approval modal first</td>
</tr>
<tr>
<td bgcolor="#eff6ff"><b>Settings Help Expander</b></td>
<td>Explains all sidebar settings</td>
<td>Click <b>What do these settings mean?</b> for inline documentation</td>
</tr>
<tr>
<td bgcolor="#ecfeff"><b>Available Tools Panel</b></td>
<td>Lists integrated agent tools</td>
<td>Reference cards: 🌤️ get_weather · 📰 get_news</td>
</tr>
<tr>
<td bgcolor="#ecfdf5"><b>API Status Indicators</b></td>
<td>Shows service connectivity</td>
<td>Green <b>OK</b> = credentials found locally · Red <b>Missing</b> = configure your local credentials file</td>
</tr>
<tr>
<td bgcolor="#fef2f2"><b>Clear Conversation</b></td>
<td>Resets session history</td>
<td>Sidebar → Session → <b>Clear Conversation</b></td>
</tr>
</table>

---

### 📊 Dashboard & Metrics

<table>
<tr>
<th width="22%" bgcolor="#2563eb" style="color:#fff;">Feature</th>
<th width="38%">What It Does</th>
<th width="40%" bgcolor="#f8fafc">How to Use</th>
</tr>
<tr>
<td><b>App Header</b></td>
<td>Branding + capability badges</td>
<td>Visible on load — shows MenkarAI, LCEL, HITL, Mistral badges</td>
</tr>
<tr>
<td><b>Status Bar</b></td>
<td>Live agent state indicator</td>
<td><span style="color:#059669;">● Ready</span> = idle · <span style="color:#d97706;">● Processing</span> = agent running · Shows approval mode</td>
</tr>
<tr>
<td bgcolor="#f0f9ff"><b>Metrics Row</b></td>
<td>Session statistics</td>
<td>Track: <b>Queries</b> · <b>Messages</b> · <b>Tools Approved</b> · <b>Default City</b></td>
</tr>
<tr>
<td bgcolor="#f0f9ff"><b>Default City Banner</b></td>
<td>Explains city behavior</td>
<td>Read tags: <i>Quick Actions → Nashik</i> · <i>Free Chat → Any City</i></td>
</tr>
<tr>
<td bgcolor="#eff6ff"><b>How It Works Guide</b></td>
<td>4-step workflow tip</td>
<td>Follow ① Configure → ② Query → ③ Approve → ④ Respond</td>
</tr>
<tr>
<td><b>Tools Showcase</b></td>
<td>4 color-coded capability cards</td>
<td>🌤️ Weather (blue) · 📰 News (violet) · 🔗 LCEL (teal) · 🛡️ HITL (amber)</td>
</tr>
<tr>
<td bgcolor="#fef2f2"><b>Stop Button</b></td>
<td>Cancel running agent</td>
<td>Status bar → <b>⏹ Stop</b> during processing</td>
</tr>
<tr>
<td bgcolor="#fef2f2"><b>Clear Button</b></td>
<td>Clear chat from status bar</td>
<td>Status bar → <b>↩ Clear</b> when idle with messages</td>
</tr>
</table>

---

### ⚡ Quick Actions

<table>
<tr>
<th bgcolor="#0ea5e9" style="color:#fff;">Button</th>
<th>Pre-filled Query</th>
<th bgcolor="#f0f9ff">Usage Steps</th>
</tr>
<tr>
<td>🌤️ <b>Weather</b></td>
<td>Current weather for default city</td>
<td>1. Set default city in sidebar<br/>2. Click <b>Weather</b><br/>3. Approve if required<br/>4. View weather in chat</td>
</tr>
<tr>
<td>📰 <b>News</b></td>
<td>Latest news for default city</td>
<td>1. Click <b>News</b><br/>2. Approve if required<br/>3. View headlines with links</td>
</tr>
<tr>
<td>🌤️ <b>Weather + News</b></td>
<td>Combined weather and news</td>
<td>1. Click <b>Weather + News</b><br/>2. Approve both tools in modal<br/>3. Agent calls get_weather + get_news</td>
</tr>
<tr>
<td>💡 <b>Capabilities</b></td>
<td>Ask what agent can do</td>
<td>1. Click <b>Capabilities</b><br/>2. Agent explains its features</td>
</tr>
</table>

> Buttons are **disabled** while processing or when an approval modal is open.

---

### 💬 Conversation & Chat

<table>
<tr>
<th width="22%" bgcolor="#2563eb" style="color:#fff;">Feature</th>
<th width="38%">What It Does</th>
<th width="40%" bgcolor="#f8fafc">How to Use</th>
</tr>
<tr>
<td><b>Chat Input</b></td>
<td>Free-form query for any city</td>
<td>Type e.g. <i>"provide latest weather and news about Pune City"</i> → press Enter</td>
</tr>
<tr>
<td bgcolor="#eff6ff"><b>Welcome Message</b></td>
<td>Onboarding when chat is empty</td>
<td>Explains default city + any-city capability automatically</td>
</tr>
<tr>
<td><b>User Bubbles</b></td>
<td>Your messages (blue, right-aligned)</td>
<td>Appear after query is approved and sent</td>
</tr>
<tr>
<td><b>Agent Bubbles</b></td>
<td>MenkarAI responses (white card)</td>
<td>Contains formatted weather, news links, and summaries</td>
</tr>
</table>

---

### 📋 Activity & Audit Log

<table>
<tr>
<th bgcolor="#d97706" style="color:#fff;">Event</th>
<th>Icon</th>
<th>When It Appears</th>
<th>Example</th>
</tr>
<tr bgcolor="#ecfdf5">
<td>Approval granted</td>
<td>✅</td>
<td>User clicks Approve & Run</td>
<td><code>tools · approved</code></td>
</tr>
<tr bgcolor="#fef2f2">
<td>Approval denied</td>
<td>❌</td>
<td>User clicks Cancel</td>
<td><code>tools · denied</code></td>
</tr>
<tr bgcolor="#eff6ff">
<td>Tool invoked</td>
<td>🔧</td>
<td>Agent calls a tool</td>
<td><code>get_weather called</code></td>
</tr>
<tr bgcolor="#eef2ff">
<td>Tool result</td>
<td>📋</td>
<td>API response received</td>
<td><code>get_news result received</code></td>
</tr>
</table>

---

### 🛡 Approval Modal

<table>
<tr>
<th width="30%" bgcolor="#fffbeb" style="color:#92400e;">Modal Element</th>
<th width="70%">Usage Detail</th>
</tr>
<tr>
<td><b>Query Preview Box</b></td>
<td>Blue info box showing your exact query — verify before approving</td>
</tr>
<tr>
<td><b>Tool Chips</b></td>
<td>🌤️ get_weather · OpenWeather &nbsp;|&nbsp; 📰 get_news · Tavily — preview of external APIs</td>
</tr>
<tr>
<td bgcolor="#eff6ff"><b>City Detection Banner</b></td>
<td>Green info: <i>City detected: Pune — will be used instead of default (Nashik)</i></td>
</tr>
<tr>
<td bgcolor="#2563eb" style="color:#fff;"><b>✅ Approve & Run</b></td>
<td>Confirms and executes the LCEL chain — tools are called, response appears in chat</td>
</tr>
<tr>
<td><b>❌ Cancel</b></td>
<td>Closes modal, logs denial in audit trail, returns to ready state</td>
</tr>
</table>

---

## 🏗 Architecture

```mermaid
flowchart TB
    subgraph UI["🖥️ MenkarAI Streamlit UI"]
        A[User Query / Quick Action]
        B[City Detection Engine]
        C{Approval Gate}
        D[Modal Dialog]
        E[Conversation Panel]
        F[Audit Log]
    end

    subgraph LCEL["🔗 LCEL Runnable Chain"]
        G[RunnableLambda · normalize]
        H[RunnableLambda · run_agent]
    end

    subgraph Agent["🤖 LangChain Agent"]
        I[Mistral AI LLM]
        J[HITL Middleware]
        K[get_weather]
        L[get_news]
    end

    subgraph External["☁️ External Services"]
        M[(OpenWeather)]
        N[(Tavily Search)]
    end

    A --> B --> C
    C -->|Requires approval| D -->|Approve| G
    C -->|Auto-approve| G
    G --> H --> I --> J
    J --> K & L
    K --> M
    L --> N
    H --> E
    J & K & L --> F

    style UI fill:#f0f9ff,stroke:#7dd3fc
    style LCEL fill:#ecfeff,stroke:#0891b2
    style Agent fill:#eef2ff,stroke:#6366f1
    style External fill:#f8fafc,stroke:#e2e8f0
```

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **UI** | Streamlit 1.58+ | Dashboard, modal dialogs, session state |
| **Orchestration** | LangChain LCEL | `input_runnable \| agent_runnable` pipe |
| **LLM** | Mistral AI | NLU and response generation |
| **Tools** | OpenWeather, Tavily | Weather data and news search |
| **Governance** | HITL + UI gates | Approval before tool execution |

---

## 🌍 City Intelligence

| Pattern Example | Detected City |
|----------------|---------------|
| `pune city weather` | Pune |
| `weather in Mumbai` | Mumbai |
| `Provide Pune city weather and news` | Pune |
| `latest news for Delhi` | Delhi |
| `about Chennai` | Chennai |
| `Pune weather and news` | Pune |

| Scenario | Agent Behavior |
|----------|---------------|
| City detected in query | Uses detected city; default ignored |
| No city + weather/news query | Falls back to sidebar default (Nashik) |
| Quick Actions | Always use sidebar default city |
| Modal preview | Shows detected city before approval |

---

## 🛡 Human-in-the-Loop Governance

### Security Properties

- Query text is **HTML-escaped** before display (XSS prevention)
- External APIs called **only after explicit approval**
- Denied tool calls logged in audit trail
- Credentials in **local gitignored config** — never exposed in UI or docs

---

## 🤖 Agent & Tools

| Component | Description |
|-----------|-------------|
| `get_weather(city)` | Live temperature and conditions via OpenWeather |
| `get_news(city)` | Top 3 news headlines via Tavily Search |
| `normalize_user_input` | LCEL RunnableLambda — cleans user input |
| `create_human_approval_middleware()` | Pluggable HITL middleware |
| `build_city_agent_chain()` | Factory for full LCEL pipe chain |
| `city_agent_chain` | Default chain for CLI usage |

---

## 💻 CLI Mode

```powershell
python ai-agents/autonomous-way/agents-human-in-the-loop-with-runnables.py
```

| Behavior | Description |
|----------|-------------|
| Interactive loop | Type queries; type `exit` to quit |
| CLI HITL | Prompts approve/deny before each tool call |
| Same tools | `get_weather` and `get_news` |
| Same LCEL chain | Identical pipeline as the UI |

---

## 📚 Learning Modules

### Runnables (`runnables/`)

| Script | Concept | Command |
|--------|---------|---------|
| `sequence-runnable.py` | LCEL pipe `prompt \| model \| parser` | `python runnables/sequence-runnable.py` |
| `sequence-runnable-manual.py` | Manual step-by-step invoke | Compare with pipe syntax |
| `sequence-runnable-chains-deprecated.py` | Legacy LLMChain | Reference only |
| `parallel-runnable.py` | RunnableParallel | Short + detailed chains |
| `parallel-runnable-dynamic-prompt-with-runnable-lambda.py` | Dynamic branch inputs | RunnableLambda per branch |
| `runnable-passthrough.py` | RunnablePassthrough | Code + explanation chain |

### Tools (`tools/`)

| Script | Concept |
|--------|---------|
| `built-in/basic.py` | Tavily search + summarization |
| `custom/own-tool.py` | Custom `@tool` decorator |
| `custom/own-tool-with-tavily.py` | Custom tool + Tavily |
| `tool-calling/tool-calling.py` | Tool calling basics |
| `tool-calling/tool-calling-with-history.py` | Tool calling + history |
| `tool-calling/tool-binding-with-memory.py` | Tool binding + memory |
| `tool-calling/tool-binding-with-memory-with-input.py` | Memory + input binding |

### AI Agents (`ai-agents/`)

| Script | Concept |
|--------|---------|
| `autonomous-way/agents.py` | Basic autonomous agent |
| `autonomous-way/agents-human-in-the-loop.py` | HITL without LCEL |
| `autonomous-way/agents-human-in-the-loop-with-runnables.py` | **Production LCEL agent** |
| `autonomous-way/agents-human-in-the-loop-with-runnables-ui.py` | **MenkarAI Streamlit UI** |
| `raw-manual/agents.py` | Manual agent implementation |

---

## 📁 Project Structure

```
Python-Runnables-Tools-Agents-Project/
├── ai-agents/autonomous-way/
│   ├── agents-human-in-the-loop-with-runnables.py      # Core LCEL agent
│   └── agents-human-in-the-loop-with-runnables-ui.py   # MenkarAI UI ★
├── runnables/                    # LCEL learning scripts
├── tools/                        # Tool calling scripts
├── docs/screenshots/             # UI walkthrough images (4 figures)
├── .gitignore
├── requirements.txt
└── README.md
```

---

## ⚙ Setup & Installation

**Prerequisites:** Python 3.10+ · pip · API accounts for Mistral AI, OpenWeather, Tavily Search

```bash
git clone <your-repo-url>
cd Python-Runnables-Tools-Agents-Project
python -m venv .venv

# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate

pip install -r requirements.txt
```

Create a local `.env` file with your API credentials.

> ⚠️ The `.env` file is gitignored and must **never** be committed or documented. The UI sidebar shows **API Status** (OK / Missing) without revealing secrets.

---

## 🚀 Running the Application

### MenkarAI Streamlit UI (Recommended)

```powershell
python -m streamlit run ai-agents/autonomous-way/agents-human-in-the-loop-with-runnables-ui.py --server.port 8503
```

Open **http://localhost:8503**

### CLI Agent

```bash
python ai-agents/autonomous-way/agents-human-in-the-loop-with-runnables.py
```

---

## 🔒 Security & Best Practices

| Practice | Implementation |
|----------|---------------|
| Credential isolation | Secrets in gitignored local config only |
| Human-in-the-Loop | Tool approval before external API calls |
| Input sanitization | HTML-escaped query display |
| Audit trail | Every tool call and approval logged |
| Synchronous execution | Reliable runs without thread race conditions |

---

## 📦 Requirements

```bash
pip install -r requirements.txt
```

Dependencies: `langchain` · `langchain-core` · `langchain-mistralai` · `langchain-community` · `streamlit` · `tavily-python` · `requests` · `rich` · `python-dotenv`

---

## 👤 Author

<div align="center">

<br/>

**Swapnil Menkar**

Mob: 8149005578

LinkedIn: [https://www.linkedin.com/in/swapnil-menkar-7051852b/](https://www.linkedin.com/in/swapnil-menkar-7051852b/)

<br/>

*Fullstack Engineer · MenkarAI with City Intelligence Agent*

<br/>

---

<sub>Built with LangChain LCEL · Human-in-the-Loop Governance · Mistral AI · Streamlit</sub>

</div>
