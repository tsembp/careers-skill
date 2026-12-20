#!/usr/bin/env python3
"""Query LinkedIn's public (logged-out) job feed and print a compact markdown table.

Discovery only. Results are never proof a role is open: verify each one on the employer page.
No login, no cookies, no account. Stops on HTTP 429 instead of retrying.

Saved searches and the tracker path come from the profile's config.json
(~/Documents/Careers/.careers/config.json, or $CAREERS_HOME/.careers/config.json).

Examples:
  linkedin_jobs.py --list
  linkedin_jobs.py --search junior-marketing-uk --age day --pages 2
  linkedin_jobs.py -k "data analyst" -l "Ireland" --level entry --age week
"""
import argparse
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ENDPOINT = "https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search"
UA = "Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101 Firefox/128.0"
AGE = {"day": "r86400", "week": "r604800", "month": "r2592000"}
LEVEL = {"intern": "1", "entry": "2", "associate": "3"}
JOBTYPE = {"fulltime": "F", "parttime": "P", "contract": "C", "temporary": "T", "internship": "I"}
WORKPLACE = {"onsite": "1", "remote": "2", "hybrid": "3"}

FIELDS = ("keywords", "location", "level", "jobtype", "workplace")


def load_config():
    home = Path(os.environ.get("CAREERS_HOME", Path.home() / "Documents" / "Careers"))
    try:
        return json.loads((home / ".careers" / "config.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def saved_searches(cfg):
    """Searches from config.json; "type" is accepted as an alias for "jobtype"."""
    out = {}
    for name, s in (cfg.get("linkedin_searches") or {}).items():
        s = dict(s)
        if "type" in s and "jobtype" not in s:
            s["jobtype"] = s.pop("type")
        out[name] = {k: s[k] for k in FIELDS if s.get(k)}
    return out


def tracker_companies(cfg):
    tracker = (cfg.get("paths") or {}).get("tracker")
    if not tracker:
        return []
    try:
        rows = Path(tracker).expanduser().read_text(encoding="utf-8").splitlines()[1:]
    except OSError:
        return []
    return [r.split("\t")[0].strip().lower() for r in rows if r.strip()]


def same_company(a, b):
    """Whole-word prefix match, so 'ion' does not match 'decagon ai solutions'."""
    a, b = re.sub(r"[^a-z0-9 ]", " ", a).split(), re.sub(r"[^a-z0-9 ]", " ", b).split()
    if not a or not b:
        return False
    n = min(len(a), len(b))
    return a[:n] == b[:n]


def csv_codes(value, table):
    return ",".join(table[v.strip()] for v in value.split(",") if v.strip())


def fetch(params, start):
    q = dict(params, start=str(start))
    url = ENDPOINT + "?" + urllib.parse.urlencode(q)
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en"})
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            return resp.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        if e.code == 429:
            sys.exit("HTTP 429 from LinkedIn: rate limited. Stop and retry later; do not loop.")
        sys.exit(f"HTTP {e.code} from LinkedIn")
    except urllib.error.URLError as e:
        sys.exit(f"Network error: {e.reason}")


def clean(text):
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", text or ""))).strip()


def parse(page):
    jobs = []
    for card in page.split("<li>")[1:]:
        link = re.search(r'base-card__full-link[^>]*href="([^"]+)"', card)
        title = re.search(r'base-search-card__title[^>]*>(.*?)</h3>', card, re.S)
        company = re.search(r'base-search-card__subtitle[^>]*>(.*?)</h4>', card, re.S)
        place = re.search(r'job-search-card__location[^>]*>(.*?)</span>', card, re.S)
        posted = re.search(r'<time[^>]*datetime="([^"]+)"[^>]*>(.*?)</time>', card, re.S)
        if not (link and title):
            continue
        url = html.unescape(link.group(1)).split("?")[0].replace("%0A", "")
        jobs.append(dict(
            title=clean(title.group(1)),
            company=clean(company.group(1)) if company else "",
            location=clean(place.group(1)) if place else "",
            posted=clean(posted.group(2)) if posted else "",
            url=url,
        ))
    return jobs


def main():
    config = load_config()
    searches = saved_searches(config)
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--search", help="name of a search saved in config.json")
    ap.add_argument("--list", action="store_true", help="list saved searches and exit")
    ap.add_argument("-k", "--keywords")
    ap.add_argument("-l", "--location")
    ap.add_argument("--age", choices=sorted(AGE), default="week")
    ap.add_argument("--level", help="intern, entry, associate (comma separated)")
    ap.add_argument("--type", dest="jobtype", help="fulltime, parttime, contract, temporary, internship")
    ap.add_argument("--workplace", help="onsite, remote, hybrid (comma separated)")
    ap.add_argument("--pages", type=int, default=2, help="pages of about 10 results (default 2)")
    ap.add_argument("--sleep", type=float, default=2.5, help="seconds between pages")
    a = ap.parse_args()

    if a.list:
        if not searches:
            print("No saved searches in config.json.")
        for name, s in sorted(searches.items()):
            print(f"{name}: " + ", ".join(f"{k}={v}" for k, v in s.items()))
        return
    if a.search and a.search not in searches:
        ap.error(f"no saved search {a.search!r}; saved: {', '.join(sorted(searches)) or 'none'}")

    cfg = dict(searches.get(a.search, {}))
    for key in FIELDS:
        val = getattr(a, key)
        if val:
            cfg[key] = val
    if not cfg.get("keywords") or not cfg.get("location"):
        ap.error("give --search, or both --keywords and --location")

    params = {"keywords": cfg["keywords"], "location": cfg["location"], "f_TPR": AGE[a.age]}
    if cfg.get("level"):
        params["f_E"] = csv_codes(cfg["level"], LEVEL)
    if cfg.get("jobtype"):
        params["f_JT"] = csv_codes(cfg["jobtype"], JOBTYPE)
    if cfg.get("workplace"):
        params["f_WT"] = csv_codes(cfg["workplace"], WORKPLACE)

    seen, jobs = set(), []
    for page in range(a.pages):
        if page:
            time.sleep(a.sleep)
        batch = parse(fetch(params, page * 10))
        if not batch:
            break
        for j in batch:
            if j["url"] not in seen:
                seen.add(j["url"])
                jobs.append(j)

    tracked = tracker_companies(config)
    print(f"LinkedIn public feed: keywords={cfg['keywords']!r} location={cfg['location']!r} "
          f"age={a.age} -> {len(jobs)} results. Discovery only: verify on the employer page.\n")
    print("| # | Title | Company | Location | Posted | In tracker | Link |")
    print("| --- | --- | --- | --- | --- | --- | --- |")
    for i, j in enumerate(jobs, 1):
        name = j["company"].lower()
        hit = "yes" if name and any(same_company(t, name) for t in tracked) else ""
        print(f"| {i} | {j['title']} | {j['company']} | {j['location']} | {j['posted']} | {hit} | {j['url']} |")


if __name__ == "__main__":
    main()
