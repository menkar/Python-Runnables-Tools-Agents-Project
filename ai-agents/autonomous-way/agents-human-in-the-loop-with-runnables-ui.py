"""
MenkarAI with City Intelligence Agent — Enterprise Streamlit UI
Powered by LangChain runnables, human-in-the-loop middleware, and Mistral AI.
"""

from __future__ import annotations

import importlib.util
import html
import os
import re
import sys
import time
import traceback
from datetime import datetime
from pathlib import Path
from typing import Any

import streamlit as st
from dotenv import load_dotenv

load_dotenv()

# ---------------------------------------------------------------------------
# Branding & constants
# ---------------------------------------------------------------------------
APP_TITLE = "MenkarAI with City Intelligence Agent"
APP_SHORT = "MenkarAI"
AUTHOR_NAME = "Swapnil Menkar"
AUTHOR_MOBILE = "8149005578"
AUTHOR_ROLE = "Fullstack Engineer"
DEFAULT_CITY = "Nashik"
AGENT_TIMEOUT_SECONDS = 120

# Known locations for word-boundary matching (longest names first at runtime).
# Regex patterns still extract cities not listed here (e.g. "weather in London").
_KNOWN_LOCATIONS: tuple[str, ...] = (
    "New Delhi", "San Francisco", "Los Angeles", "New York", "Hong Kong",
    "Bengaluru", "Bangalore", "Mumbai", "Delhi", "Pune", "Nashik", "Hyderabad",
    "Chennai", "Kolkata", "Ahmedabad", "Jaipur", "Lucknow", "Kanpur", "Nagpur",
    "Indore", "Thane", "Bhopal", "Visakhapatnam", "Patna", "Vadodara", "Ghaziabad",
    "Ludhiana", "Agra", "Noida", "Gurugram", "Gurgaon", "Faridabad", "Meerut",
    "Rajkot", "Varanasi", "Srinagar", "Amritsar", "Chandigarh", "Coimbatore",
    "Kochi", "Kozhikode", "Thiruvananthapuram", "Mysuru", "Mysore", "Surat",
    "Ranchi", "Guwahati", "Dehradun", "Shimla", "Panaji", "Goa", "Punjab",
    "Maharashtra", "Karnataka", "Tamil Nadu", "Gujarat", "Rajasthan", "Kerala",
    "London", "Paris", "Dubai", "Singapore", "Tokyo", "Sydney", "Toronto",
)

_CITY_STOP_WORDS: frozenset[str] = frozenset({
    "a", "an", "the", "me", "my", "our", "your", "any", "some", "this", "that",
    "provide", "give", "show", "tell", "get", "fetch", "share", "find", "need",
    "want", "please", "help", "what", "how", "when", "where", "which", "who",
    "why", "can", "could", "would", "will", "do", "does", "did", "is", "are",
    "was", "were", "latest", "current", "today", "now", "full", "complete",
    "detailed", "general", "about", "regarding", "details", "information",
    "update", "updates", "report", "summary", "city", "weather", "news",
    "temperature", "forecast", "climate", "headline", "headlines", "condition",
    "conditions", "and", "or", "with", "for", "from", "into", "of", "in", "at",
    "on", "to", "by", "as", "assistant", "agent", "capabilities",
})

_CITY_EXTRACT_PATTERNS: tuple[re.Pattern[str], ...] = (
    # "pune city", "new york city" — max 3 tokens before "city" avoids "as a city"
    re.compile(
        r"\b([A-Za-z]+(?:\s+[A-Za-z]+){0,2})\s+city\b",
        re.IGNORECASE,
    ),
    # "weather in Pune", "news for Mumbai"
    re.compile(
        r"(?:weather|news|temperature|forecast|climate|headlines?)\s+"
        r"\b(?:in|of|for|at)\s+([A-Za-z][A-Za-z\s'-]{0,38}?)"
        r"(?:[\?.,!]|$|\s+(?:and|with|details|information|please))",
        re.IGNORECASE,
    ),
    # "in Pune weather", "for Delhi news"
    re.compile(
        r"\b(?:in|of|for|at)\s+([A-Za-z][A-Za-z\s'-]{0,38}?)\s+"
        r"(?:city|weather|news|temperature|forecast|climate|headlines?)",
        re.IGNORECASE,
    ),
    # "Provide pune city weather", "Give Mumbai news details"
    re.compile(
        r"(?:provide|give|show|get|tell|share|fetch|find|need|want)\s+"
        r"([A-Za-z][A-Za-z\s'-]{0,38}?)\s+"
        r"(?:city\s+)?(?:weather|news|details|information|update|report)",
        re.IGNORECASE,
    ),
    # "Pune weather and news", "Mumbai temperature today"
    re.compile(
        r"\b([A-Za-z][A-Za-z\s'-]{0,38}?)\s+"
        r"(?:weather|news|temperature|forecast|climate|headlines?)"
        r"(?:\s+and|\s+details|\s+information|\?|\.|$|\s+for|\s+in|\s+of)",
        re.IGNORECASE,
    ),
    # "about Pune", "regarding Mumbai"
    re.compile(
        r"\b(?:about|regarding|on)\s+([A-Za-z][A-Za-z\s'-]{0,38}?)"
        r"(?:[\?.,!]|$|\s+(?:weather|news|city|details|information))",
        re.IGNORECASE,
    ),
)

_KNOWN_LOCATIONS_SORTED: tuple[str, ...] = tuple(
    sorted(_KNOWN_LOCATIONS, key=len, reverse=True)
)

AGENT_DIR = Path(__file__).resolve().parent
if str(AGENT_DIR) not in sys.path:
    sys.path.insert(0, str(AGENT_DIR))

_spec = importlib.util.spec_from_file_location(
    "city_agent_module",
    AGENT_DIR / "agents-human-in-the-loop-with-runnables.py",
)
agent_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(agent_module)

st.set_page_config(page_title=APP_TITLE, page_icon="🏙️", layout="wide", initial_sidebar_state="expanded")

# ---------------------------------------------------------------------------
# CSS
# ---------------------------------------------------------------------------
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
:root {
    --primary:#2563eb; --primary-light:#dbeafe; --primary-dark:#1d4ed8;
    --brand:#0ea5e9; --brand-light:#e0f2fe; --brand-dark:#0369a1;
    --accent-teal:#0891b2; --accent-teal-light:#ecfeff;
    --accent-violet:#6366f1; --accent-violet-light:#eef2ff;
    --accent-amber:#d97706; --accent-amber-light:#fffbeb;
    --surface:#fff; --background:#f1f5f9; --border:#e2e8f0;
    --text-primary:#0f172a; --text-secondary:#475569; --text-muted:#64748b;
    --success:#059669; --success-bg:#ecfdf5;
    --warning:#d97706; --warning-bg:#fffbeb;
    --danger:#dc2626; --danger-bg:#fef2f2;
    --info-bg:#eff6ff; --city-bg:#f0f9ff; --city-border:#7dd3fc;
    --radius:12px; --shadow:0 1px 3px rgba(15,23,42,.08),0 4px 12px rgba(15,23,42,.04);
}
html,body,[class*="css"]{font-family:'Inter',-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;color:var(--text-primary);}
.stApp{background:linear-gradient(180deg,#f8fafc 0%,#eef2f7 100%);}
.block-container{padding-top:1.25rem;padding-bottom:2rem;max-width:1200px;}
.app-header{background:var(--surface);border:1px solid var(--border);border-radius:var(--radius);padding:1.25rem 1.75rem;margin-bottom:1rem;box-shadow:var(--shadow);}
.app-header h1{font-size:1.65rem;font-weight:700;margin:0 0 .35rem;line-height:1.3;letter-spacing:-.02em;}
.app-header h1 .brand{color:var(--brand-dark);}
.app-header .subtitle{font-size:.82rem;font-weight:600;color:var(--brand);text-transform:uppercase;letter-spacing:.08em;margin-bottom:.4rem;}
.app-header p{font-size:.95rem;color:var(--text-secondary);margin:0;line-height:1.5;}
.badge-row{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:.85rem;}
.badge{display:inline-flex;align-items:center;padding:.3rem .75rem;border-radius:999px;font-size:.78rem;font-weight:600;border:1px solid var(--border);background:var(--background);color:var(--text-secondary);}
.badge-primary{background:var(--primary-light);color:var(--primary-dark);border-color:#bfdbfe;}
.status-bar{background:var(--surface);border:1px solid var(--border);border-radius:var(--radius);padding:.65rem 1rem;margin-bottom:1rem;box-shadow:var(--shadow);}
.card-title{font-size:.82rem;font-weight:600;text-transform:uppercase;letter-spacing:.06em;color:var(--text-muted);margin-bottom:.65rem;}
.metric-box{background:var(--background);border:1px solid var(--border);border-radius:10px;padding:.75rem;text-align:center;}
.metric-box-highlight{background:var(--city-bg);border:1px solid var(--city-border);border-radius:10px;padding:.75rem;text-align:center;}
.metric-value{font-size:1.25rem;font-weight:700;color:var(--primary);}
.metric-value-city{font-size:1.25rem;font-weight:700;color:var(--brand-dark);}
.metric-label{font-size:.75rem;color:var(--text-muted);margin-top:.15rem;}

.city-banner{
    background:linear-gradient(135deg,var(--city-bg) 0%,var(--brand-light) 100%);
    border:1px solid var(--city-border);border-radius:var(--radius);
    padding:1rem 1.25rem;margin-bottom:1rem;box-shadow:var(--shadow);
}
.city-banner .city-title{font-size:.78rem;font-weight:700;text-transform:uppercase;letter-spacing:.07em;color:var(--brand-dark);margin-bottom:.35rem;}
.city-banner .city-name{font-size:1.5rem;font-weight:700;color:var(--text-primary);margin:0;line-height:1.2;}
.city-banner .city-desc{font-size:.86rem;color:var(--text-secondary);margin:.45rem 0 0;line-height:1.55;}
.city-banner .city-tags{display:flex;flex-wrap:wrap;gap:.4rem;margin-top:.65rem;}
.city-tag{font-size:.72rem;font-weight:600;padding:.22rem .6rem;border-radius:999px;background:var(--surface);border:1px solid #bae6fd;color:var(--brand-dark);}

.tools-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:.75rem;margin-bottom:1rem;}
.tool-card{
    background:var(--surface);border:1px solid var(--border);border-radius:var(--radius);
    padding:1rem 1.1rem;box-shadow:var(--shadow);border-top:3px solid var(--primary);
}
.tool-card.weather{border-top-color:var(--brand);}
.tool-card.news{border-top-color:var(--accent-violet);}
.tool-card.lcel{border-top-color:var(--accent-teal);}
.tool-card.hitl{border-top-color:var(--accent-amber);}
.tool-card .tool-icon{font-size:1.35rem;margin-bottom:.35rem;}
.tool-card .tool-name{font-size:.92rem;font-weight:700;color:var(--text-primary);margin:0 0 .25rem;}
.tool-card .tool-api{font-size:.72rem;font-weight:600;color:var(--brand-dark);text-transform:uppercase;letter-spacing:.04em;margin-bottom:.35rem;}
.tool-card .tool-desc{font-size:.8rem;color:var(--text-secondary);margin:0;line-height:1.45;}

.sidebar-city-box{
    background:var(--city-bg);border:1px solid var(--city-border);
    border-radius:10px;padding:.85rem;margin:.5rem 0 1rem;text-align:center;
}
.sidebar-city-box .label{font-size:.68rem;font-weight:700;text-transform:uppercase;letter-spacing:.06em;color:var(--brand-dark);}
.sidebar-city-box .value{font-size:1.15rem;font-weight:700;color:var(--text-primary);margin-top:.15rem;}
.sidebar-city-box .hint{font-size:.72rem;color:var(--text-muted);margin-top:.35rem;line-height:1.4;}

.how-it-works{
    background:var(--info-bg);border:1px solid #bfdbfe;border-radius:var(--radius);
    padding:.85rem 1.1rem;margin-bottom:1rem;font-size:.84rem;color:var(--text-secondary);line-height:1.55;
}
.how-it-works strong{color:var(--text-primary);}
.how-it-works .step{display:inline-block;font-weight:600;color:var(--primary-dark);margin-right:.15rem;}

.status-bar{background:var(--surface);border:1px solid var(--border);border-radius:var(--radius);padding:.75rem 1rem;margin-bottom:1rem;box-shadow:var(--shadow);}
.status-bar-inner{display:flex;flex-wrap:wrap;align-items:center;gap:.65rem;}
.city-pill{
    display:inline-flex;align-items:center;gap:.35rem;
    background:var(--city-bg);border:1px solid var(--city-border);
    padding:.3rem .75rem;border-radius:999px;font-size:.8rem;font-weight:600;color:var(--brand-dark);
}
.chat-user,.chat-assistant,.chat-system{padding:.9rem 1.1rem;border-radius:var(--radius);margin-bottom:.75rem;line-height:1.6;font-size:.94rem;border:1px solid var(--border);}
.chat-user{background:var(--primary-light);border-color:#bfdbfe;margin-left:1.5rem;}
.chat-assistant{background:var(--surface);margin-right:1.5rem;}
.chat-system{background:var(--info-bg);border-color:#bfdbfe;font-size:.88rem;color:var(--text-secondary);}
.chat-meta{font-size:.75rem;color:var(--text-muted);margin-bottom:.35rem;font-weight:600;}
.action-panel{background:var(--warning-bg);border:1px solid #fcd34d;border-radius:var(--radius);padding:1rem 1.15rem;margin-bottom:1rem;}
.action-panel h4{margin:0 0 .45rem;color:#92400e;font-size:1rem;}
.action-panel p{margin:0 0 .35rem;color:#78350f;font-size:.88rem;line-height:1.5;}

/* Streamlit native dialog — enterprise modal styling */
div[data-testid="stDialog"]>div{
    border-radius:14px!important;border:1px solid var(--border)!important;
    box-shadow:0 20px 60px rgba(15,23,42,.18)!important;
}
div[data-testid="stDialog"] header{font-family:'Inter',sans-serif!important;}
.modal-query-box{
    background:var(--info-bg);border:1px solid #bfdbfe;border-radius:10px;
    padding:.85rem 1rem;margin:.5rem 0;font-size:.92rem;color:var(--text-primary);line-height:1.55;
}
.modal-tool-chip{
    display:inline-flex;align-items:center;gap:.3rem;
    background:var(--surface);border:1px solid var(--border);
    padding:.4rem .75rem;border-radius:8px;font-size:.82rem;font-weight:600;
    margin:.25rem .35rem .25rem 0;color:var(--text-secondary);
}
.modal-tool-chip.weather{border-left:3px solid var(--brand);}
.modal-tool-chip.news{border-left:3px solid var(--accent-violet);}
.config-hint{font-size:.78rem;color:var(--text-muted);line-height:1.45;margin-top:.25rem;}
.status-ok{color:var(--success);background:var(--success-bg);padding:.2rem .55rem;border-radius:6px;font-size:.78rem;font-weight:600;}
.status-busy{color:var(--warning);background:var(--warning-bg);padding:.2rem .55rem;border-radius:6px;font-size:.78rem;font-weight:600;}
.status-missing{color:var(--danger);background:var(--danger-bg);padding:.2rem .55rem;border-radius:6px;font-size:.78rem;font-weight:600;}
section[data-testid="stSidebar"]{background:var(--surface);border-right:1px solid var(--border);}
.sidebar-section{font-size:.78rem;font-weight:700;text-transform:uppercase;letter-spacing:.06em;color:var(--text-muted);margin:1rem 0 .5rem;}
.sidebar-brand{background:linear-gradient(135deg,var(--brand-light) 0%,var(--primary-light) 100%);border:1px solid #bae6fd;border-radius:var(--radius);padding:1rem;text-align:center;margin-bottom:1rem;}
.sidebar-brand .brand-name{font-size:1.1rem;font-weight:700;color:var(--brand-dark);margin:0;}
.sidebar-brand .brand-tagline{font-size:.72rem;font-weight:600;color:var(--text-secondary);letter-spacing:.06em;text-transform:uppercase;margin-top:.25rem;}
.app-footer{text-align:center;color:var(--text-muted);font-size:.82rem;padding:1.5rem 1rem 1rem;border-top:1px solid var(--border);margin-top:1.5rem;background:var(--surface);border-radius:var(--radius);box-shadow:var(--shadow);}
.app-footer .author-name{font-size:1rem;font-weight:700;color:var(--text-primary);margin-bottom:.2rem;}
.app-footer .author-contact{font-size:.88rem;color:var(--text-secondary);}
.app-footer .author-role{font-size:.85rem;font-weight:600;color:var(--brand-dark);margin:.15rem 0 .85rem;}
.app-footer .footer-divider{height:1px;background:var(--border);margin:.85rem auto;max-width:420px;}
.app-footer .footer-meta{font-size:.78rem;line-height:1.6;}
@media(max-width:768px){
    .chat-user{margin-left:.25rem;}.chat-assistant{margin-right:.25rem;}
    .app-header h1{font-size:1.2rem;}
    .block-container{padding-left:1rem;padding-right:1rem;}
    .tools-grid{grid-template-columns:1fr;}
    .city-banner .city-name{font-size:1.25rem;}
    .status-bar-inner{flex-direction:column;align-items:flex-start;}
}
div[data-testid="stButton"]>button{border-radius:8px;font-weight:600;font-size:.88rem;}
div[data-testid="stButton"]>button[kind="primary"]{background:var(--primary);border:none;}
div[data-testid="stChatInput"] textarea{border-radius:10px!important;}
</style>
""",
    unsafe_allow_html=True,
)


# ---------------------------------------------------------------------------
# Core logic
# ---------------------------------------------------------------------------
def init_session_state() -> None:
    defaults = {
        "messages": [],
        "audit_log": [],
        "invoke_status": "idle",
        "last_error": None,
        "tools_approved": 0,
        "tools_denied": 0,
        "total_queries": 0,
        "current_query": "",
        "incoming_query": None,
        "pending_query": "",
        "pending_gate": None,
        "default_city": DEFAULT_CITY,
        "confirm_before_send": False,
        "status_message": None,
        "processing_started_at": None,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


def is_busy() -> bool:
    return st.session_state.invoke_status == "running"


def check_api_configuration() -> dict[str, bool]:
    return {
        "Mistral AI": bool(os.getenv("MISTRAL_API_KEY")),
        "OpenWeather": bool(os.getenv("OPEN_WEATHER_API_KEY")),
        "Tavily Search": bool(os.getenv("TAVILY_API_KEY")),
    }


def _normalize_city_candidate(raw: str) -> str:
    """Trim filler words and title-case a city candidate."""
    words = raw.strip().split()
    while words and words[0].lower() in _CITY_STOP_WORDS:
        words.pop(0)
    while words and words[-1].lower() in _CITY_STOP_WORDS:
        words.pop()
    if not words:
        return ""
    if len(words) == 1:
        return words[0].title()
    return " ".join(word.title() for word in words)


def _is_valid_city_candidate(city: str) -> bool:
    if not city or len(city) > 40:
        return False
    words = city.lower().split()
    if not words or len(words) > 4:
        return False
    if all(w in _CITY_STOP_WORDS for w in words):
        return False
    if len(city.replace(" ", "")) < 2:
        return False
    return True


def _match_city_from_patterns(query: str) -> str | None:
    for pattern in _CITY_EXTRACT_PATTERNS:
        match = pattern.search(query)
        if not match:
            continue
        city = _normalize_city_candidate(match.group(1))
        if _is_valid_city_candidate(city):
            return city
    return None


def _match_city_from_gazetteer(query: str) -> str | None:
    """Match known city/state names by word boundary (longest name wins)."""
    query_lower = query.lower()
    for location in _KNOWN_LOCATIONS_SORTED:
        if re.search(rf"\b{re.escape(location.lower())}\b", query_lower):
            return location
    return None


def detect_city_in_query(query: str) -> str | None:
    """Extract city or region if the user mentions one in free text."""
    if not query or not query.strip():
        return None
    return _match_city_from_patterns(query) or _match_city_from_gazetteer(query)


def enrich_query_for_agent(query: str, default_city: str) -> str:
    """
    Nashik (or sidebar default) is used for quick actions only.
    If user mentions another city in free text, the agent must use that city.
    """
    mentioned = detect_city_in_query(query)
    if mentioned:
        return (
            f"{query}\n\n"
            f"[Instruction: The user asked about '{mentioned}'. "
            f"Use '{mentioned}' as the target city for tools. "
            f"Default city '{default_city}' applies only when no city is specified.]"
        )
    return (
        f"{query}\n\n"
        f"[Instruction: No specific city was detected. "
        f"You may use default city '{default_city}' if a city is needed for tools.]"
    )


def resolve_pending_gate(settings: dict[str, Any]) -> str | None:
    """Decide which single inline gate to show — avoids multi-screen back-and-forth."""
    confirm = settings["confirm_before_send"]
    tools = not settings["auto_approve"]
    if confirm and tools:
        return "confirm_and_tools"
    if confirm:
        return "confirm_query"
    if tools:
        return "approve_tools"
    return None


def cancel_pending() -> None:
    st.session_state.pending_query = ""
    st.session_state.pending_gate = None
    st.session_state.incoming_query = None


def cancel_and_reset(hard: bool = False) -> None:
    st.session_state.invoke_status = "idle"
    cancel_pending()
    st.session_state.processing_started_at = None
    if hard:
        st.session_state.messages = []
        st.session_state.audit_log = []
        st.session_state.last_error = None
    st.session_state.status_message = "cancelled"


def extract_tool_activity(agent_result: dict) -> list[dict]:
    activities = []
    if not agent_result or "messages" not in agent_result:
        return activities
    for msg in agent_result.get("messages", []):
        for tc in getattr(msg, "tool_calls", None) or []:
            activities.append({"type": "tool_call", "name": tc.get("name", "unknown"), "args": tc.get("args", {})})
        if getattr(msg, "type", "") == "tool" or msg.__class__.__name__ == "ToolMessage":
            activities.append({
                "type": "tool_result",
                "name": getattr(msg, "name", "tool"),
                "content": str(getattr(msg, "content", ""))[:200],
            })
    return activities


def build_chain() -> Any:
    middleware = agent_module.create_human_approval_middleware(lambda _n, _c: "yes")
    return agent_module.build_city_agent_chain(middleware=[middleware])


def apply_agent_result(result: dict, query: str) -> None:
    st.session_state.messages.append({
        "role": "assistant",
        "content": result["bot_reply"],
        "timestamp": datetime.now().strftime("%H:%M:%S"),
    })
    for activity in extract_tool_activity(result.get("agent_result", {})):
        st.session_state.audit_log.append(
            {**activity, "timestamp": datetime.now().strftime("%H:%M:%S"), "query": query}
        )
    st.session_state.status_message = "success"


def apply_agent_error(error_msg: str) -> None:
    st.session_state.messages.append({
        "role": "assistant",
        "content": f"An error occurred while processing your request.\n\n{error_msg}",
        "timestamp": datetime.now().strftime("%H:%M:%S"),
    })
    st.session_state.status_message = "error"


def run_agent_sync(raw_query: str, default_city: str) -> None:
    agent_query = enrich_query_for_agent(raw_query, default_city)
    st.session_state.current_query = raw_query
    st.session_state.total_queries += 1
    st.session_state.invoke_status = "running"
    st.session_state.processing_started_at = time.time()
    try:
        with st.spinner("Running MenkarAI LCEL runnable chain..."):
            result = build_chain().invoke(agent_query)
        apply_agent_result(result, raw_query)
    except Exception as exc:
        apply_agent_error(str(exc))
    finally:
        st.session_state.invoke_status = "idle"
        st.session_state.processing_started_at = None


def queue_user_query(query: str) -> None:
    if query.strip():
        st.session_state.incoming_query = query.strip()


def start_query_flow(query: str, settings: dict[str, Any]) -> None:
    st.session_state.pending_query = query
    gate = resolve_pending_gate(settings)
    if gate:
        st.session_state.pending_gate = gate
    else:
        execute_query(query, settings)


def execute_query(raw_query: str, settings: dict[str, Any]) -> None:
    if not raw_query.strip():
        return
    st.session_state.messages.append({
        "role": "user",
        "content": raw_query,
        "timestamp": datetime.now().strftime("%H:%M:%S"),
    })
    if st.session_state.pending_gate in ("approve_tools", "confirm_and_tools"):
        st.session_state.tools_approved += 1
        st.session_state.audit_log.append({
            "type": "approval",
            "name": "tools (get_weather, get_news)",
            "decision": "approved",
            "timestamp": datetime.now().strftime("%H:%M:%S"),
        })
    cancel_pending()
    run_agent_sync(raw_query, settings["default_city"])


def handle_incoming_query(settings: dict[str, Any]) -> None:
    query = st.session_state.get("incoming_query")
    if not query or is_busy():
        st.session_state.incoming_query = None
        return
    st.session_state.incoming_query = None
    start_query_flow(query, settings)


def get_quick_prompts(default_city: str) -> dict[str, str]:
    return {
        "weather": f"What is the current weather in {default_city}?",
        "news": f"Share the latest news about {default_city}.",
        "both": f"Give me weather and latest news for {default_city}.",
        "help": "What can you help me with as a city assistant?",
    }


# ---------------------------------------------------------------------------
# UI
# ---------------------------------------------------------------------------
def render_header() -> None:
    st.markdown(
        f"""
<div class="app-header">
    <div class="subtitle">{APP_SHORT} · Enterprise AI Platform</div>
    <h1>🏙️ <span class="brand">{APP_SHORT}</span> with City Intelligence Agent</h1>
    <p>Enterprise city assistant with LCEL runnables, human-in-the-loop governance, and live weather &amp; news tools.</p>
    <div class="badge-row">
        <span class="badge badge-primary">{APP_SHORT}</span>
        <span class="badge badge-primary">LCEL Runnables</span>
        <span class="badge">Human-in-the-Loop</span>
        <span class="badge">Mistral AI</span>
    </div>
</div>""",
        unsafe_allow_html=True,
    )


def render_status_bar(settings: dict[str, Any]) -> None:
    city = html.escape(settings["default_city"])
    mode = "Auto-approve" if settings["auto_approve"] else "Approval required"
    confirm = " · Confirm ON" if settings["confirm_before_send"] else ""
    if is_busy():
        elapsed = int(time.time() - (st.session_state.processing_started_at or time.time()))
        status_html = f"<span class='status-busy'>Processing · {elapsed}s</span>"
    else:
        status_html = f"<span class='status-ok'>Ready</span> <span style='color:#64748b;font-size:.82rem;'>{mode}{confirm}</span>"

    st.markdown(
        f"""
<div class="status-bar">
    <div class="status-bar-inner">
        {status_html}
        <span class="city-pill">📍 Default City: {city}</span>
        <span style="font-size:.78rem;color:#64748b;">Chat accepts any city · Quick actions use default</span>
    </div>
</div>""",
        unsafe_allow_html=True,
    )

    c1, c2 = st.columns([5, 1])
    with c2:
        if is_busy():
            if st.button("⏹ Stop", use_container_width=True, key="bar_stop"):
                cancel_and_reset()
                st.rerun()
        elif st.session_state.messages and st.button("↩ Clear", use_container_width=True, key="bar_clear"):
            cancel_and_reset(hard=True)
            st.rerun()


def render_city_banner(default_city: str) -> None:
    city = html.escape(default_city)
    st.markdown(
        f"""
<div class="city-banner">
    <div class="city-title">📍 Default City Configuration</div>
    <p class="city-name">{city}</p>
    <p class="city-desc">
        Quick Action buttons (Weather, News) use <strong>{city}</strong> automatically.
        In the chat box you can ask about <strong>any city</strong> — e.g.
        <em>"weather in Mumbai"</em> or <em>"latest news for Delhi"</em>.
    </p>
    <div class="city-tags">
        <span class="city-tag">Quick Actions → {city}</span>
        <span class="city-tag">Free Chat → Any City</span>
        <span class="city-tag">Change in Sidebar</span>
    </div>
</div>""",
        unsafe_allow_html=True,
    )


def render_tools_showcase() -> None:
    st.markdown('<div class="card-title">Available Agent Tools & Capabilities</div>', unsafe_allow_html=True)
    st.markdown(
        """
<div class="tools-grid">
    <div class="tool-card weather">
        <div class="tool-icon">🌤️</div>
        <p class="tool-api">OpenWeather API</p>
        <p class="tool-name">get_weather</p>
        <p class="tool-desc">Live temperature, conditions &amp; forecast for Indian cities.</p>
    </div>
    <div class="tool-card news">
        <div class="tool-icon">📰</div>
        <p class="tool-api">Tavily Search</p>
        <p class="tool-name">get_news</p>
        <p class="tool-desc">Latest headlines and news snippets for any city.</p>
    </div>
    <div class="tool-card lcel">
        <div class="tool-icon">🔗</div>
        <p class="tool-api">LangChain LCEL</p>
        <p class="tool-name">Runnable Chain</p>
        <p class="tool-desc">Input → normalize → agent invoke → formatted reply.</p>
    </div>
    <div class="tool-card hitl">
        <div class="tool-icon">🛡️</div>
        <p class="tool-api">Governance</p>
        <p class="tool-name">Human-in-the-Loop</p>
        <p class="tool-desc">Approve tool usage before external APIs are called.</p>
    </div>
</div>""",
        unsafe_allow_html=True,
    )


def render_how_it_works(default_city: str) -> None:
    city = html.escape(default_city)
    st.markdown(
        f"""
<div class="how-it-works">
    <span class="step">①</span> Set default city ({city}) in sidebar &nbsp;→&nbsp;
    <span class="step">②</span> Use Quick Actions or type in chat &nbsp;→&nbsp;
    <span class="step">③</span> Approve if required &nbsp;→&nbsp;
    <span class="step">④</span> Agent calls tools &amp; responds.<br>
    <strong>Tip:</strong> Mention a different city in chat and the agent will use that city instead of the default.
</div>""",
        unsafe_allow_html=True,
    )


def render_metrics(settings: dict[str, Any]) -> None:
    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.markdown(f'<div class="metric-box"><div class="metric-value">{st.session_state.total_queries}</div><div class="metric-label">Queries</div></div>', unsafe_allow_html=True)
    with m2:
        st.markdown(f'<div class="metric-box"><div class="metric-value">{len(st.session_state.messages)}</div><div class="metric-label">Messages</div></div>', unsafe_allow_html=True)
    with m3:
        st.markdown(f'<div class="metric-box"><div class="metric-value">{st.session_state.tools_approved}</div><div class="metric-label">Tools Approved</div></div>', unsafe_allow_html=True)
    with m4:
        city = html.escape(settings["default_city"])
        st.markdown(
            f'<div class="metric-box-highlight"><div class="metric-value-city">📍 {city}</div><div class="metric-label">Default City</div></div>',
            unsafe_allow_html=True,
        )


def _gate_titles() -> dict[str, str]:
    return {
        "confirm_query": "Confirm Your Query",
        "approve_tools": "Approve Tool Usage",
        "confirm_and_tools": "Confirm Query & Tool Approval",
    }


@st.dialog("MenkarAI · Review & Approve", width="large")
def show_approval_modal(settings: dict[str, Any]) -> None:
    """Professional modal dialog — appears centered, no scrolling required."""
    gate = st.session_state.pending_gate
    query = st.session_state.pending_query
    if not gate or not query:
        return

    titles = _gate_titles()
    st.markdown(f"#### {titles.get(gate, 'Action Required')}")
    st.caption("Review your request before the agent processes it.")

    st.markdown("**Your query**")
    st.markdown(f'<div class="modal-query-box">{html.escape(query)}</div>', unsafe_allow_html=True)

    if gate in ("approve_tools", "confirm_and_tools"):
        st.markdown("**Tools the agent may call**")
        st.markdown(
            """
<span class="modal-tool-chip weather">🌤️ get_weather · OpenWeather</span>
<span class="modal-tool-chip news">📰 get_news · Tavily Search</span>
""",
            unsafe_allow_html=True,
        )
        st.caption("External APIs are called only after you approve.")

    detected = detect_city_in_query(query)
    default_city = html.escape(settings["default_city"])
    if detected:
        st.info(f"City detected: **{detected}** — will be used instead of default ({settings['default_city']}).")
    elif any(k in query.lower() for k in ("weather", "news", "temperature")):
        st.info(f"No city detected in query — agent may use default city **{settings['default_city']}**.")

    if gate in ("confirm_query", "confirm_and_tools"):
        st.caption("Please verify the query text is correct before proceeding.")

    st.markdown("---")
    btn1, btn2 = st.columns(2)
    with btn1:
        if st.button("✅ Approve & Run", type="primary", use_container_width=True, key="modal_approve"):
            execute_query(query, settings)
            st.rerun()
    with btn2:
        if st.button("❌ Cancel", use_container_width=True, key="modal_cancel"):
            if gate in ("approve_tools", "confirm_and_tools"):
                st.session_state.tools_denied += 1
                st.session_state.audit_log.append({
                    "type": "approval",
                    "name": "tools (get_weather, get_news)",
                    "decision": "denied",
                    "timestamp": datetime.now().strftime("%H:%M:%S"),
                })
            cancel_pending()
            st.rerun()


def open_approval_modal_if_needed(settings: dict[str, Any]) -> None:
    """Open approval modal immediately after query submission."""
    if st.session_state.pending_gate and st.session_state.pending_query:
        show_approval_modal(settings)


def render_quick_actions(settings: dict[str, Any]) -> None:
    city = html.escape(settings["default_city"])
    st.markdown('<div class="card-title">Quick Actions</div>', unsafe_allow_html=True)
    st.markdown(
        f"""<div class="how-it-works" style="margin-bottom:.75rem;padding:.65rem 1rem;">
        Buttons below pre-fill queries for <strong>{city}</strong>.
        To query another city, type directly in the chat box below.</div>""",
        unsafe_allow_html=True,
    )
    prompts = get_quick_prompts(settings["default_city"])
    busy = is_busy() or bool(st.session_state.pending_gate)

    def _h(key: str):
        return lambda: queue_user_query(prompts[key])

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.button("🌤️ Weather", use_container_width=True, disabled=busy, key="qa_weather", on_click=_h("weather"))
    with c2:
        st.button("📰 News", use_container_width=True, disabled=busy, key="qa_news", on_click=_h("news"))
    with c3:
        st.button("🌤️ Weather + News", use_container_width=True, disabled=busy, key="qa_both", on_click=_h("both"))
    with c4:
        st.button("💡 Capabilities", use_container_width=True, disabled=busy, key="qa_help", on_click=_h("help"))


def render_workspace(settings: dict[str, Any]) -> None:
    render_metrics(settings)
    render_city_banner(settings["default_city"])
    render_how_it_works(settings["default_city"])
    render_tools_showcase()
    st.markdown("")

    render_quick_actions(settings)
    st.markdown("---")

    chat_col, audit_col = st.columns([2.2, 1])
    with chat_col:
        st.markdown('<div class="card-title">Conversation</div>', unsafe_allow_html=True)
        if not st.session_state.messages:
            st.markdown(
                f"""<div class="chat-system"><div class="chat-meta">System · {APP_SHORT}</div>
                Welcome! Default city is <strong>{settings['default_city']}</strong>.
                Quick actions use this city. In chat you can ask about <strong>any city</strong>
                (e.g. "weather in Pune").</div>""",
                unsafe_allow_html=True,
            )
        else:
            for msg in st.session_state.messages:
                css = {"user": "chat-user", "assistant": "chat-assistant"}.get(msg["role"], "chat-system")
                label = {"user": "You", "assistant": f"{APP_SHORT} City Agent"}.get(msg["role"], "System")
                content = html.escape(msg["content"]).replace("\n", "<br>")
                st.markdown(
                    f'<div class="{css}"><div class="chat-meta">{label} · {msg.get("timestamp","")}</div>{content}</div>',
                    unsafe_allow_html=True,
                )

    with audit_col:
        st.markdown('<div class="card-title">Activity & Audit Log</div>', unsafe_allow_html=True)
        if not st.session_state.audit_log:
            st.caption("Tool calls and approvals appear here.")
        else:
            for entry in reversed(st.session_state.audit_log[-12:]):
                t = entry.get("type", "")
                if t == "approval":
                    icon = "✅" if entry.get("decision") == "approved" else "❌"
                    st.markdown(f"{icon} **{entry.get('name')}** · {entry.get('decision')}")
                elif t == "tool_call":
                    st.markdown(f"🔧 **{entry.get('name')}** called")
                elif t == "tool_result":
                    st.markdown(f"📋 **{entry.get('name')}** result received")
                else:
                    st.markdown(f"• {entry}")

    busy = is_busy() or bool(st.session_state.pending_gate)
    user_input = st.chat_input(
        f"Ask about any city (default: {settings['default_city']}) — e.g. weather in Pune...",
        disabled=busy,
        key="chat_input",
    )
    if user_input and not busy:
        queue_user_query(user_input)
        st.rerun()


def render_footer() -> None:
    st.markdown(
        f"""
<div class="app-footer">
    <div class="author-name">{AUTHOR_NAME}</div>
    <div class="author-contact">Mob: {AUTHOR_MOBILE}</div>
    <div class="author-role">{AUTHOR_ROLE}</div>
    <div class="footer-divider"></div>
    <div class="footer-meta">{APP_TITLE} · Human-in-the-Loop · LangChain LCEL Runnables</div>
</div>""",
        unsafe_allow_html=True,
    )


def render_sidebar() -> dict[str, Any]:
    with st.sidebar:
        st.markdown(
            f'<div class="sidebar-brand"><p class="brand-name">{APP_SHORT}</p><p class="brand-tagline">City Intelligence Agent</p></div>',
            unsafe_allow_html=True,
        )
        st.markdown("### ⚙️ Control Panel")
        st.markdown('<div class="sidebar-section">Configuration</div>', unsafe_allow_html=True)

        st.session_state.default_city = (
            st.text_input(
                "Default City",
                value=st.session_state.default_city or DEFAULT_CITY,
                help="Used by Quick Actions only. Chat queries can mention any city.",
                placeholder="Nashik",
            ).strip() or DEFAULT_CITY
        )

        st.markdown(
            f"""
<div class="sidebar-city-box">
    <div class="label">Active Default City</div>
    <div class="value">📍 {html.escape(st.session_state.default_city)}</div>
    <div class="hint">Quick Actions use this city.<br>Chat accepts any city you type.</div>
</div>""",
            unsafe_allow_html=True,
        )

        approval_mode = st.selectbox(
            "Tool Approval Mode",
            ["Require approval before tool use", "Auto-approve all tools"],
            help="When required, a modal dialog asks you to approve before the agent runs.",
        )
        auto_approve = approval_mode == "Auto-approve all tools"

        st.session_state.confirm_before_send = st.toggle(
            "Confirm before sending query",
            value=st.session_state.confirm_before_send,
            help="Shows a review step before the agent processes your message.",
        )

        with st.expander("What do these settings mean?"):
            st.markdown(
                """
**Default City (Nashik)**  
Used only for **Quick Action** buttons. Does not limit chat — type any city freely.

**Tool Approval Mode**  
- *Require approval*: modal popup before agent calls weather/news APIs  
- *Auto-approve*: agent runs immediately (fastest)

**Confirm before sending query**  
Review your message in a **centered modal** before sending. Combined with tool approval in one dialog.
                """
            )

        st.markdown('<div class="sidebar-section">Available Tools</div>', unsafe_allow_html=True)
        st.markdown(
            """
<div class="tool-card weather" style="margin-bottom:.5rem;padding:.75rem;">
    <p class="tool-name" style="font-size:.85rem;margin:0;">🌤️ get_weather</p>
    <p class="tool-desc">OpenWeather · Indian cities</p>
</div>
<div class="tool-card news" style="margin-bottom:1rem;padding:.75rem;">
    <p class="tool-name" style="font-size:.85rem;margin:0;">📰 get_news</p>
    <p class="tool-desc">Tavily · Latest city news</p>
</div>""",
            unsafe_allow_html=True,
        )

        st.markdown('<div class="sidebar-section">API Status</div>', unsafe_allow_html=True)
        api_status = check_api_configuration()
        for svc, ok in api_status.items():
            cls = "status-ok" if ok else "status-missing"
            st.markdown(f"**{svc}** <span class='{cls}'>{'OK' if ok else 'Missing'}</span>", unsafe_allow_html=True)

        st.markdown('<div class="sidebar-section">Session</div>', unsafe_allow_html=True)
        if st.button("🗑️ Clear Conversation", use_container_width=True, key="sb_clear"):
            cancel_and_reset(hard=True)
            st.rerun()

    return {
        "default_city": st.session_state.default_city,
        "auto_approve": auto_approve,
        "confirm_before_send": st.session_state.confirm_before_send,
        "api_status": api_status,
    }


def main() -> None:
    init_session_state()
    settings = render_sidebar()
    handle_incoming_query(settings)

    # Modal opens immediately — user never needs to scroll up to confirm
    open_approval_modal_if_needed(settings)

    render_header()
    render_status_bar(settings)

    if not settings["api_status"]["Mistral AI"]:
        st.error("Mistral API key missing in `.env`.")
        st.stop()

    status = st.session_state.get("status_message")
    if status == "success":
        st.success("✅ Response received.")
        st.session_state.status_message = None
    elif status == "error":
        st.error("❌ See conversation for error details.")
        st.session_state.status_message = None
    elif status == "cancelled":
        st.warning("Cancelled.")
        st.session_state.status_message = None

    if is_busy():
        st.info("🔄 Processing… click **Stop** to cancel.")
        render_footer()
        st.stop()

    render_workspace(settings)
    render_footer()


if __name__ == "__main__":
    main()
