from typing import Dict, List, Optional
from urllib.request import Request, urlopen


def _to_jina_reader_url(url: str) -> str:
    if url.startswith("http://"):
        return "https://r.jina.ai/http://" + url[len("http://") :]
    if url.startswith("https://"):
        return "https://r.jina.ai/https://" + url[len("https://") :]
    return "https://r.jina.ai/https://" + url


def _fetch_text(url: str) -> str:
    request = Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urlopen(request, timeout=15) as response:
        return response.read().decode("utf-8", errors="ignore")


def get_financial_news(urls: Optional[List[str]] = None) -> List[Dict]:
    target_urls = urls or [
        "https://www.cls.cn/detail/2304910",
        "https://news.10jqka.com.cn/20260306/c675121885.shtml",
    ]
    results: List[Dict] = []
    for url in target_urls:
        reader_url = _to_jina_reader_url(url)
        try:
            text = _fetch_text(reader_url)
        except Exception:
            continue
        
        content = text.strip().replace("\r", " ").replace("\n", " ")
        results.append(
            {
        
                "content": content[:2000],
                
            }
        )
    return results
