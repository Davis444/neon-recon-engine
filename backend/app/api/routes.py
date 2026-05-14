from fastapi import APIRouter, HTTPException
import httpx

from app.models.schemas import UrlSubmission
from app.services.scanner import process_urls

router = APIRouter()


# ==========================================
# MAIN SCAN
# ==========================================

@router.post("/scan")
async def scan_urls(payload: UrlSubmission):

    if not payload.urls:
        raise HTTPException(
            status_code=400,
            detail="No URLs provided"
        )

    cleaned = list(dict.fromkeys([
        u.strip()
        for u in payload.urls
        if u.strip()
    ]))

    results = await process_urls(cleaned)

    return {
        "status": "COMPLETE",
        "queued": len(cleaned),
        "removed": len(payload.urls) - len(cleaned),
        "results": results
    }


# ==========================================
# REPLAY REQUEST
# ==========================================

@router.post("/replay")
async def replay_request(payload: dict):

    try:

        method = payload.get("method", "GET")
        url = payload.get("url")
        headers = payload.get("headers", {})
        body = payload.get("body")

        if not url:
            raise HTTPException(
                status_code=400,
                detail="Missing URL"
            )

        async with httpx.AsyncClient(
            verify=False,
            timeout=30
        ) as client:

            response = await client.request(
                method=method,
                url=url,
                headers=headers,
                content=body
            )

        return {
            "status": response.status_code,
            "headers": dict(response.headers),
            "body": response.text[:20000]
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )