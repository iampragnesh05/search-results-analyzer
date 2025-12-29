import time
from datetime import datetime
import uuid
import pandas as pd

from src.providers.google_cse import search_keyword
from src.utils import normalize_keyword, get_domain
from src.db import insert_run, insert_result

def run_batch(keywords, gl="in", hl="en", sleep_s=1.0):
    created_at = datetime.utcnow().isoformat()
    run_id = uuid.uuid4().hex[:12]

    clean = [normalize_keyword(k) for k in keywords]
    clean = [k for k in clean if k]
    clean = list(dict.fromkeys(clean))  # dedupe, keep order

    # learning limit: 10
    clean = clean[:10]

    insert_run(run_id, created_at, gl, hl, len(clean))

    all_rows = []

    for kw in clean:
        try:
            data = search_keyword(kw, gl=gl, hl=hl, num=10)
            items = data.get("items", [])
            if not items:
                insert_result(run_id, kw, None, None, None, None, None, error="No results")
                continue

            for i, item in enumerate(items, start=1):
                title = item.get("title")
                url = item.get("link")
                snippet = item.get("snippet")
                domain = get_domain(url or "")
                insert_result(run_id, kw, i, title, url, domain, snippet, error=None)
                all_rows.append({
                    "run_id": run_id,
                    "keyword": kw,
                    "position": i,
                    "title": title,
                    "url": url,
                    "domain": domain,
                    "snippet": snippet,
                    "error": None
                })

        except Exception as e:
            insert_result(run_id, kw, None, None, None, None, None, error=str(e))
            all_rows.append({
                "run_id": run_id,
                "keyword": kw,
                "position": None,
                "title": None,
                "url": None,
                "domain": None,
                "snippet": None,
                "error": str(e)
            })

        time.sleep(sleep_s)

    return run_id, pd.DataFrame(all_rows)
