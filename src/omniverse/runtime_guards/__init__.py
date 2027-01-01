"""Pure-stdlib runtime guards for OMNIVERSE (Wave 4).

- `http_middleware`: Pure-ASGI strict CSP headers (L03-18), per-route token-bucket
  rate limiting (L03-19), and fail-closed prompt-injection preflight (L03-12).
- `bm25_stemmer`: Zero-dependency morphological stemmer & FTS5 query builder (Hermes pattern).
- `loop_guard`: Hard `max_steps`, repeated-call oscillation, and wall-clock guards (L05-29).
"""

from omniverse.runtime_guards.bm25_stemmer import (
    build_stemmed_fts_query,
    stem_text,
    stem_token,
)
from omniverse.runtime_guards.http_middleware import (
    DEFAULT_CSP,
    GuardrailsPreflightMiddleware,
    RateLimitMiddleware,
    SecurityHeadersMiddleware,
    TokenBucketRateLimiter,
)
from omniverse.runtime_guards.loop_guard import (
    AgentLoopGuard,
    LoopLimitExceededError,
)

__all__ = [
    "DEFAULT_CSP",
    "AgentLoopGuard",
    "GuardrailsPreflightMiddleware",
    "LoopLimitExceededError",
    "RateLimitMiddleware",
    "SecurityHeadersMiddleware",
    "TokenBucketRateLimiter",
    "build_stemmed_fts_query",
    "stem_text",
    "stem_token",
]
