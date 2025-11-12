
import requests
from typing import Dict

def _fallback_duckduckgo(query: str) -> Dict:
    """Very simple fallback using DuckDuckGo HTML results (no API key required)."""
    q = requests.utils.quote(query)
    url = f"https://duckduckgo.com/html/?q={q}"
    try:
        r = requests.get(url, timeout=10, headers={'User-Agent': 'Mozilla/5.0'})
        if r.ok:
            import re
            m = re.search(r'<a class="result__a" href="([^"]+)".*?>(.*?)</a>', r.text)
            if m:
                title = re.sub('<.*?>','', m.group(2))
                return {"answer": "Quick snippet (fallback).",
                        "sources": [{"title": title, "url": m.group(1)}]}
    except Exception:
        pass
    return {"answer": "", "sources": []}

def simple_answer(query: str, tav_key: str = "") -> Dict:
    if tav_key:
        try:
            from tavily import TavilyClient
            client = TavilyClient(api_key=tav_key)
            res = client.search(query, search_depth="basic", include_answer=True)
            sources = [{"title": x.get("title",""), "url": x.get("url","")}
                       for x in res.get("results", [])][:3]
            return {"answer": res.get("answer",""), "sources": sources}
        except Exception:
            # fall through to fallback
            pass
    return _fallback_duckduckgo(query)
