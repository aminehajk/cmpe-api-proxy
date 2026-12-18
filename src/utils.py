"""
Module for the definition of utility functions
"""
from fastapi.responses import JSONResponse, Response
from loguru import logger

HOP_BY_HOP = {
    "connection","keep-alive","proxy-authenticate","proxy-authorization","te","trailers",
    "transfer-encoding","upgrade","content-length","content-encoding"
}

def _safe_headers(h: dict) -> dict:
    return {k: v for k, v in h.items() if k.lower() not in HOP_BY_HOP}

def generate_json_response(resp) -> JSONResponse:
    # Si Terraform renvoie déjà du JSON, on le re-sert en JSON propre
    try:
        payload = resp.json()
        logger.debug(f"JSON generated: '{payload}'")
        out = JSONResponse(content=payload, status_code=resp.status_code)

        for k, v in _safe_headers(resp.headers).items():
            if k.lower() == "content-type":  # laissé à JSONResponse
                continue
            out.headers.setdefault(k, v)
        return out
    except ValueError:
        # Pas du JSON (rare ici) → renvoyer tel quel, sans Content-Length/TE
        return Response(
            content=resp.content,
            status_code=resp.status_code,
            media_type=resp.headers.get("content-type"),
            headers=_safe_headers(resp.headers),
        )
