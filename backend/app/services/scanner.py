import asyncio
import hashlib
import re
import time
import traceback
from collections import Counter
from urllib.parse import urlparse, parse_qs

from bs4 import BeautifulSoup
from playwright.async_api import async_playwright

from app.services.url import normalize_url


# ==========================================
# CONFIG
# ==========================================

HEADLESS = False

SLOW_MO = 50

KEEP_BROWSER_OPEN = False

MAX_REQUESTS = 500
MAX_RESPONSES = 500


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


# ==========================================
# MANUAL LOGIN WAIT
# ==========================================

async def wait_for_manual_login():

    print("\n" + "=" * 60)
    print("MANUAL LOGIN MODE")
    print("=" * 60)

    print("\nBrowser is waiting for authentication.")

    print("""
Instructions:

1. Log into the website manually
2. Complete MFA / CAPTCHA if needed
3. Navigate to the desired authenticated page
4. Return to this terminal
5. Press ENTER to begin scraping
""")

    loop = asyncio.get_event_loop()

    await loop.run_in_executor(
        None,
        input,
        "Press ENTER when ready to scrape..."
    )

    print("\nLogin confirmed.")
    print("Beginning authenticated scrape...\n")


# ==========================================
# MAIN PROCESSOR
# ==========================================

async def process_urls(urls: list[str]):

    sem = asyncio.Semaphore(3)

    async def runner(url):

        async with sem:
            return await process_url(url)

    return await asyncio.gather(*(runner(u) for u in urls))


# ==========================================
# SINGLE URL PROCESSOR
# ==========================================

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

    browser = None

    try:

        async with async_playwright() as p:

            # ==========================================
            # LAUNCH BROWSER
            # ==========================================

            browser = await p.chromium.launch(
                headless=HEADLESS,
                slow_mo=SLOW_MO,
                args=[
                    "--start-maximized"
                ]
            )

            context = await browser.new_context(
                ignore_https_errors=True,
                viewport={"width": 1440, "height": 900},
            )

            page = await context.new_page()

            # ==========================================
            # REQUEST INTERCEPTION
            # ==========================================

            async def on_request(req):

                try:

                    parsed = urlparse(req.url)

                    request_id = hashlib.md5(
                        req.url.encode()
                    ).hexdigest()[:10]

                    query = parse_qs(parsed.query)

                    for k in query.keys():
                        parameters.add(k)

                    request_data = {
                        "id": request_id,
                        "url": req.url,
                        "method": req.method,
                        "resource": req.resource_type,
                        "host": parsed.netloc,
                        "path": parsed.path,
                        "query": query,
                        "headers": dict(req.headers),
                    }

                    if len(requests) < MAX_REQUESTS:
                        requests.append(request_data)

                    endpoints.add(
                        f"{parsed.scheme}://{parsed.netloc}{parsed.path}"
                    )

                    if ".js" in req.url:
                        js_files.add(req.url)

                except Exception as e:
                    print("request error:", e)

            async def on_response(res):

                try:

                    headers = dict(res.headers)

                    response_data = {
                        "url": res.url,
                        "status": res.status,
                        "headers": headers,
                    }

                    if len(responses) < MAX_RESPONSES:
                        responses.append(response_data)

                    for h in SECURITY_HEADERS:

                        if h in headers:
                            security_headers[h] = headers[h]

                except Exception as e:
                    print("response error:", e)

            page.on(
                "request",
                lambda req: asyncio.create_task(on_request(req))
            )

            page.on(
                "response",
                lambda res: asyncio.create_task(on_response(res))
            )

            # ==========================================
            # NAVIGATE
            # ==========================================

            print(f"\nOpening: {url}")

            await page.goto(
                url,
                wait_until="domcontentloaded",
                timeout=90000
            )

            # ==========================================
            # MANUAL LOGIN
            # ==========================================

            await wait_for_manual_login()

            # ==========================================
            # WAIT FOR POST-LOGIN NETWORK
            # ==========================================

            try:

                await page.wait_for_load_state(
                    "networkidle",
                    timeout=15000
                )

            except:
                pass

            # ==========================================
            # AUTO SCROLL
            # ==========================================

            await auto_scroll(page)

            # ==========================================
            # COLLECT PAGE DATA
            # ==========================================

            html = await page.content()

            try:
                text = await page.inner_text("body")
            except:
                text = ""

            try:
                title = await page.title()
            except:
                title = ""

            cookies = await context.cookies()

            # ==========================================
            # HTML ANALYSIS
            # ==========================================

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

            # ==========================================
            # SECRET DETECTION
            # ==========================================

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

            duration = round(time.time() - start, 2)

            technologies = detect_technologies(html)

            result = {
                "url": url,
                "title": title,
                "overview": build_overview(url, technologies),

                "technologies": technologies,

                "endpoints": sorted(list(endpoints))[:300],

                "javascript": sorted(list(js_files))[:200],

                "keywords": extract_keywords(text),

                "parameters": sorted(list(parameters)),

                "cookies": cookies[:100],

                "requests": requests,

                "responses": responses,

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

            # ==========================================
            # KEEP BROWSER OPEN (OPTIONAL)
            # ==========================================

            if KEEP_BROWSER_OPEN:

                print("\nBrowser left open.")
                print("Close it manually when finished.\n")

                while True:
                    await asyncio.sleep(3600)

            await browser.close()

            return result

    except Exception as e:

        traceback.print_exc()

        if browser:
            try:
                await browser.close()
            except:
                pass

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


# ==========================================
# AUTO SCROLL
# ==========================================

async def auto_scroll(page):

    await page.evaluate("""
        async () => {

            await new Promise((resolve) => {

                let total = 0;

                const distance = 500;

                const timer = setInterval(() => {

                    window.scrollBy(0, distance);

                    total += distance;

                    if (total >= document.body.scrollHeight) {

                        clearInterval(timer);

                        resolve();

                    }

                }, 200);

            });

        }
    """)

    await page.wait_for_timeout(2500)


# ==========================================
# STATUS CODE SUMMARY
# ==========================================

def summarize_status_codes(responses):

    result = {}

    for r in responses:

        code = str(r.get("status", 0))

        result[code] = result.get(code, 0) + 1

    return result


# ==========================================
# SITE MAP BUILDER
# ==========================================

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


# ==========================================
# TECH DETECTION
# ==========================================

def detect_technologies(html):

    h = html.lower()

    found = []

    for sig, tech in TECH_SIGNATURES.items():

        if sig in h:
            found.append(tech)

    return found


# ==========================================
# KEYWORD EXTRACTION
# ==========================================

def extract_keywords(text):

    words = re.findall(r"\b[a-zA-Z]{5,}\b", text.lower())

    return [
        w for w, _
        in Counter(words).most_common(20)
    ]


# ==========================================
# RISK SCORING
# ==========================================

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


# ==========================================
# OVERVIEW
# ==========================================

def build_overview(url, tech):

    host = urlparse(url).netloc

    if tech:
        return f"{host} using {', '.join(tech)}"

    return f"{host} website"