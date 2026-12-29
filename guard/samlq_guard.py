"""Strict reader for SAML HTTP-Redirect query strings.

Parse the raw query exactly once, refuse anything ambiguous, and hand back both the
decoded values and the raw substrings the signature covers, so the bytes you verify
are the bytes you read.
"""
from urllib.parse import unquote_plus

SAML_KEYS = ("SAMLRequest", "SAMLResponse", "RelayState", "SigAlg", "Signature")

class Ambiguous(ValueError):
    pass

def read_redirect_query(raw: str):
    raw = raw[1:] if raw.startswith("?") else raw
    if ";" in raw:
        raise Ambiguous("semicolon in query: parsers disagree on ';' as a separator")
    seen, raw_pairs = {}, {}
    for part in filter(None, raw.split("&")):
        rk, _, rv = part.partition("=")
        key = unquote_plus(rk)
        norm = key.strip().lower()
        hit = next((k for k in SAML_KEYS if k.lower() == norm), None)
        if hit is None:
            continue
        if key != hit:
            raise Ambiguous(f"non-canonical spelling of {hit!r}: {rk!r}")
        if rk != hit:
            raise Ambiguous(f"percent-encoded key for {hit!r}: {rk!r}")
        if hit in seen:
            raise Ambiguous(f"duplicate {hit}")
        seen[hit], raw_pairs[hit] = unquote_plus(rv), part
    msg = "SAMLRequest" if "SAMLRequest" in seen else "SAMLResponse"
    if msg not in seen or ("SAMLRequest" in seen and "SAMLResponse" in seen):
        raise Ambiguous("need exactly one of SAMLRequest / SAMLResponse")
    # SAML bindings 3.4.4.1: signed octets are the raw, still-encoded pairs in this order
    signed = "&".join(raw_pairs[k] for k in (msg, "RelayState", "SigAlg") if k in raw_pairs)
    return seen, signed
