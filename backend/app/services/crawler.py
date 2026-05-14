from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

MAX_DEPTH = 2
MAX_PAGES = 25


async def crawl_site(context, base_url, depth=0, visited=None):
    if visited is None:
        visited = set()

    if depth > MAX_DEPTH or len(visited) >= MAX_PAGES:
        return []

    if base_url in visited:
        return []

    visited.add(base_url)

    results = []

    try:
        page = await context.new_page()
        await page.goto(base_url, wait_until="domcontentloaded", timeout=45000)
        await page.wait_for_timeout(1500)

        html = await page.content()
        soup = BeautifulSoup(html, "lxml")

        results.append({
            "url": base_url,
            "title": await page.title()
        })

        host = urlparse(base_url).netloc

        links = [
            urljoin(base_url, a["href"])
            for a in soup.find_all("a", href=True)
            if urlparse(urljoin(base_url, a["href"])).netloc == host
        ]

        await page.close()

        for link in links[:8]:
            results.extend(await crawl_site(context, link, depth + 1, visited))

    except:
        pass

    return results