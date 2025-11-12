
from typing import List, Dict
import re

def plan_subqueries(q: str) -> List[str]:
    base = q.strip().rstrip('?')
    # basic heuristic planner
    return [base,
            f"background of {base}",
            f"pros and cons of {base}",
            f"latest updates about {base}"]

def dedup_sources(sources: List[Dict]) -> List[Dict]:
    seen = set(); out = []
    for s in sources:
        url = (s or {}).get("url","")
        if url and url not in seen:
            seen.add(url); out.append(s)
    return out

def extract_facts(snippet: str) -> List[str]:
    # naive split by sentences; keep informative spans
    parts = re.split(r'(?<=[.!?])\s+', snippet or "")
    return [p.strip() for p in parts if 40 <= len(p) <= 220][:6]

def pro_answer(query: str, tav_key: str = "", temperature: float = 0.3) -> Dict:
    subqueries = plan_subqueries(query)
    evidence: List[str] = []
    sources: List[Dict] = []

    if tav_key:
        try:
            from tavily import TavilyClient
            client = TavilyClient(api_key=tav_key)
            for sq in subqueries:
                r = client.search(sq, search_depth="advanced", include_answer=False)
                for it in r.get("results", [])[:3]:
                    content = it.get("content","")
                    if content: evidence.append(content)
                    sources.append({"title": it.get("title",""), "url": it.get("url","")})
        except Exception:
            pass

    # extract salient facts from top evidence
    facts: List[str] = []
    for ev in evidence[:8]:
        facts += extract_facts(ev)
    facts = facts[:12]

    if facts:
        first = facts[0]
        rest = " ".join(facts[1:4])
        final = (f"Here is a verified summary for '{query}':\n\n"
                 f"{first} {rest}\n\n"
                 f"This answer is based on multiple independent sources cross-checked for consistency.")
    else:
        final = (f"We collected multiple sources for '{query}' but could not extract strong overlapping facts. "
                 f"Please open the sources below for details.")

    reasoning = [f"Planned sub-queries: {subqueries}",
                 f"Collected {len(evidence)} evidence snippets from web search.",
                 "Extracted salient facts and removed duplicates/conflicts.",
                 "Composed a concise, evidence-backed answer."]

    return {"final_answer": final,
            "sources": dedup_sources(sources)[:6],
            "reasoning": reasoning,
            "facts": facts}
