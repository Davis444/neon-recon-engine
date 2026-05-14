import asyncio
import hashlib
import json
import re
import time
import traceback
from collections import Counter
from urllib.parse import urlparse, parse_qs

from bs4 import BeautifulSoup
from playwright.async_api import async_playwright

from app.services.url import normalize_url


TECH_SIGNATURES = {
    "react": "React",
    "_next": "Next.js",
    "vue": "Vue",
    "angular": "Angular",
    "graphql": "GraphQL",
    "cloudflare": "Cloudflare",
    "tailwind": "TailwindCSS",
    "stripe": "Stripe",
    "shopify": "Shopify",
    "wordpress": "WordPress",
}


SECURITY_HEADERS = [
    "content-security-policy",
    "x-frame-options",
    "x-content-type-options",
    "strict-transport-security",
    "referrer-policy",
]


async def process_urls(urls: list[str]):
    sem = asyncio.Semaphore(3)

    async def runner(url):
        async with sem:
            return await process_url(url)

    return await asyncio.gather(*(runner(u) for u in urls))


async def process_url(url: str):
    url = normalize_url(url)

    requests = []
    responses = []

    endpoints = set()
    js_files = set()
    secrets = set()
    parameters = set()

    html = ""
    text = ""
    title = ""

    cookies = []
    security_headers = {}

    start = time.time()

    try:

        async with async_playwright() as p:

            browser = await p.chromium.launch(
                headless=False,
                slow_mo=50
            )

            context = await browser.new_context(
                ignore_https_errors=True,
                viewport={"width": 1440, "height": 900},
            )

            page = await context.new_page()

            # ---------------------------
            # REQUEST INTERCEPTION
            # ---------------------------

            async def on_request(req):

                try:

                    parsed = urlparse(req.url)

                    request_id = hashlib.md5(
                        req.url.encode()
                    ).hexdigest()[:10]

                    query = parse_qs(parsed.query)

                    for k in query.keys():
                        parameters.add(k)

                    requests.append({
                        "id": request_id,
                        "url": req.url,
                        "method": req.method,
                        "resource": req.resource_type,
                        "host": parsed.netloc,
                        "path": parsed.path,
                        "query": query,
                        "headers": dict(req.headers),
                    })

                    endpoints.add(
                        f"{parsed.scheme}://{parsed.netloc}{parsed.path}"
                    )

                    if ".js" in req.url:
                        js_files.add(req.url)

                except Exception as e:
                    print("request error", e)

            async def on_response(res):

                try:

                    headers = dict(res.headers)

                    responses.append({
                        "url": res.url,
                        "status": res.status,
                        "headers": headers,
                    })

                    for h in SECURITY_HEADERS:
                        if h in headers:
                            security_headers[h] = headers[h]

                except Exception as e:
                    print("response error", e)

            page.on(
                "request",
                lambda req: asyncio.create_task(on_request(req))
            )

            page.on(
                "response",
                lambda res: asyncio.create_task(on_response(res))
            )

            # ---------------------------
            # NAVIGATION
            # ---------------------------

            await page.goto(
                url,
                wait_until="networkidle",
                timeout=90000
            )

            await auto_scroll(page)

            html = await page.content()

            try:
                text = await page.inner_text("body")
            except:
                pass

            try:
                title = await page.title()
            except:
                pass

            cookies = await context.cookies()

            # ---------------------------
            # HTML ANALYSIS
            # ---------------------------

            soup = BeautifulSoup(html, "lxml")

            for script in soup.find_all("script", src=True):

                src = script.get("src")

                if src:
                    js_files.add(src)

            endpoint_matches = re.findall(
                r'https?:\/\/[^\s"\']+|\/api\/[a-zA-Z0-9_\-/]+',
                html
            )

            for match in endpoint_matches:
                endpoints.add(match)

            # secrets

            secret_patterns = [
                r"sk_live_[0-9a-zA-Z]+",
                r"AIza[0-9A-Za-z\-_]{35}",
                r"Bearer\s+[A-Za-z0-9\-._~+/]+=*",
            ]

            combined = html + "\n" + text

            for pattern in secret_patterns:

                matches = re.findall(pattern, combined)

                for m in matches:
                    secrets.add(str(m))

            await browser.close()

        duration = round(time.time() - start, 2)

        technologies = detect_technologies(html)

        return {
            "url": url,
            "title": title,
            "overview": build_overview(url, technologies),

            "technologies": technologies,

            "endpoints": sorted(list(endpoints))[:300],

            "javascript": sorted(list(js_files))[:200],

            "keywords": extract_keywords(text),

            "parameters": sorted(list(parameters)),

            "cookies": cookies[:100],

            "requests": requests[:500],

            "responses": responses[:500],

            "security_headers": security_headers,

            "missing_security_headers": [
                h for h in SECURITY_HEADERS
                if h not in security_headers
            ],

            "secrets": list(secrets),

            "status_codes": summarize_status_codes(responses),

            "site_map": build_site_map(endpoints),

            "duration": duration,

            "risk": calculate_risk(
                endpoints,
                requests,
                secrets,
                security_headers
            ),

            "error": None
        }

    except Exception as e:

        traceback.print_exc()

        return {
            "url": url,
            "title": "",
            "overview": "",
            "technologies": [],
            "endpoints": [],
            "javascript": [],
            "keywords": [],
            "parameters": [],
            "cookies": [],
            "requests": [],
            "responses": [],
            "security_headers": {},
            "missing_security_headers": [],
            "status_codes": {},
            "site_map": {},
            "duration": 0,
            "risk": "UNKNOWN",
            "error": str(e)
        }


async def auto_scroll(page):

    await page.evaluate("""
        async () => {
            await new Promise((resolve) => {

                let total = 0;

                const distance = 400;

                const timer = setInterval(() => {

                    window.scrollBy(0, distance);

                    total += distance;

                    if (total >= document.body.scrollHeight) {

                        clearInterval(timer);

                        resolve();

                    }

                }, 250);

            });
        }
    """)

    await page.wait_for_timeout(3000)


def summarize_status_codes(responses):

    result = {}

    for r in responses:

        code = str(r.get("status", 0))

        result[code] = result.get(code, 0) + 1

    return result


def build_site_map(endpoints):

    tree = {}

    for endpoint in endpoints:

        try:

            path = urlparse(endpoint).path

            parts = [p for p in path.split("/") if p]

            current = tree

            for part in parts:

                if part not in current:
                    current[part] = {}

                current = current[part]

        except:
            pass

    return tree


def detect_technologies(html):

    h = html.lower()

    found = []

    for sig, tech in TECH_SIGNATURES.items():

        if sig in h:
            found.append(tech)

    return found


def extract_keywords(text):

    words = re.findall(r"\b[a-zA-Z]{5,}\b", text.lower())

    return [
        w for w, _
        in Counter(words).most_common(20)
    ]


def calculate_risk(
    endpoints,
    requests,
    secrets,
    security_headers
):

    score = 0

    score += len(endpoints)
    score += len(requests) // 2

    if secrets:
        score += 50

    missing = len(SECURITY_HEADERS) - len(security_headers)

    score += missing * 5

    if score > 200:
        return "HIGH"

    if score > 80:
        return "MEDIUM"

    return "LOW"


def build_overview(url, tech):

    host = urlparse(url).netloc

    if tech:
        return f"{host} using {', '.join(tech)}"

    return f"{host} website"