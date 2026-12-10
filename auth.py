"""auth.py - JWT middleware. Swap to Team 1 RS256/JWKS by editing ONLY this file.
Returns 401 with code AUTH_REQUIRED / INVALID_TOKEN / TOKEN_EXPIRED.
"""
import hmac
import os
from functools import wraps

import jwt
from dotenv import load_dotenv
from flask import g, jsonify, request

import audit_logger

load_dotenv()

JWT_SECRET = os.environ.get("JWT_SECRET", "")
INTERNAL_SERVICE_TOKEN = os.environ.get("INTERNAL_SERVICE_TOKEN", "")
ALGORITHMS = ["HS256"]   # pinned: the token must NOT choose its own algorithm
# Week 3: T1_JWKS_URL -> switch ALGORITHMS to ["RS256"] and fetch keys via PyJWKClient


def _deny(code):
    audit_logger.log_event(
        "auth_failed", severity="WARNING",
        request_id=getattr(g, "request_id", None),
        client_ip=request.remote_addr, status_code=401,
        details={"code": code, "path": request.path},
    )
    return jsonify({"error": code}), 401


def _verify(token):
    """Return claims or raise jwt exceptions. Only function to change for RS256."""
    return jwt.decode(
        token, JWT_SECRET, algorithms=ALGORITHMS,
        options={"require": ["exp", "sub"]},
    )


def require_jit_jwt(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        header = request.headers.get("Authorization", "")
        if not header.startswith("Bearer ") or len(header) < 20:
            return _deny("AUTH_REQUIRED")
        token = header[7:].strip()
        try:
            claims = _verify(token)
        except jwt.ExpiredSignatureError:
            return _deny("TOKEN_EXPIRED")
        except jwt.PyJWTError:
            return _deny("INVALID_TOKEN")
        g.claims = claims
        g.actor_sub = claims.get("sub")
        return fn(*args, **kwargs)
    return wrapper


def require_internal_service(fn):
    """For Team 10 -> Team 4 callbacks (X-Internal-Service-Token header)."""
    @wraps(fn)
    def wrapper(*args, **kwargs):
        sent = request.headers.get("X-Internal-Service-Token", "")
        if not INTERNAL_SERVICE_TOKEN or not hmac.compare_digest(sent, INTERNAL_SERVICE_TOKEN):
            return _deny("AUTH_REQUIRED")
        g.actor_sub = "service:t10"
        return fn(*args, **kwargs)
    return wrapper
