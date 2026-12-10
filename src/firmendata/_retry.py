"""Retry policy, kept as pure functions so sync and async share one brain.

Three rules do the real work:

* **429 is always safe to retry, on any method.** The server rejects a
  rate-limited call *before* the handler runs — nothing happened, nothing was
  billed. Its ``Retry-After`` is authoritative: the client waits that long
  (plus up to a quarter second of jitter), and when it asks for longer than
  :data:`MAX_RETRY_DELAY_SECONDS` the ``RateLimitError`` is raised at once
  instead of hanging the call. A 503's ``Retry-After`` is honoured the same
  way.

* **5xx and connection failures are retried only for idempotent methods.**
  A ``POST /v1/subscriptions`` that fails with a 502 may well have created the
  subscription before the proxy gave up; retrying it would create a second
  one. GET and DELETE can be repeated safely, POST cannot.

* **Live calls are never replayed once they may have been billed.**
  ``fetch_realtime=true`` requests and document listings and downloads are
  billed when the server finishes them, whether or not the client is still
  waiting. A timeout, a gateway timeout, a connection that broke after the
  request went out, or a 5xx that is not the API's own problem document (a
  proxy's 502, Cloudflare's 520–524, an HTML error page) is therefore not
  retried — the call may have completed, and a retry could be billed a second
  time. Only a 5xx problem document from the API itself is retried: the API
  never bills a call whose handler failed.

Backoff is exponential with **full jitter** (``random(0, base * 2**n)``)
rather than a fixed ramp: when many clients trip the same limit at once, an
undithered backoff simply reconvenes them all at the same instant.
"""

from __future__ import annotations

import random

#: Methods that may be replayed after an ambiguous failure.
IDEMPOTENT_METHODS = frozenset({"GET", "HEAD", "OPTIONS", "PUT", "DELETE"})

DEFAULT_MAX_RETRIES = 2
#: The longest the client waits between two attempts, in seconds.
MAX_RETRY_DELAY_SECONDS = 20.0
_BASE_DELAY_SECONDS = 0.5
_MAX_DELAY_SECONDS = MAX_RETRY_DELAY_SECONDS
#: Added on top of a server's ``Retry-After``, so clients that were told the
#: same wait do not all come back in the same instant.
_RETRY_AFTER_JITTER_SECONDS = 0.25


def live_call_may_have_completed(status_code: int, *, from_api: bool) -> bool:
    """Whether a live call answered with ``status_code`` may still be billed.

    ``from_api`` is ``True`` when the body is the API's own RFC 7807 problem
    document (``application/problem+json`` with a FirmenData ``type``). The API
    never bills a call whose handler failed, so such a 5xx is safe to replay.
    Anything else — a timeout status, a proxy's 502, Cloudflare's 520–524 or an
    HTML error page — may have come back after the server finished the call.
    """
    if status_code in (408, 504):
        return True
    return status_code >= 500 and not from_api


def should_retry(
        *,
        method: str,
        status_code: int | None,
        attempt: int,
        max_retries: int,
        retry_after: float | None = None,
        live: bool = False,
        request_sent: bool = True,
        from_api: bool = False,
) -> bool:
    """Whether to make attempt ``attempt + 1``.

    ``status_code`` is ``None`` for a transport failure (no response);
    ``request_sent`` is ``False`` only when that failure provably happened
    before the request left the client. ``retry_after`` is a 429's or 503's
    ``Retry-After`` in seconds. ``live`` marks a call billed when the server
    finishes it (``fetch_realtime=true``, document listings and downloads).
    ``from_api`` marks an error body that is the API's own problem document.
    """
    if attempt >= max_retries:
        return False

    idempotent = method.upper() in IDEMPOTENT_METHODS

    if status_code is None:          # connection reset, timeout, DNS
        # A live call that may have arrived could be billed twice.
        return idempotent and not (live and request_sent)
    if status_code == 429:           # never executed — replayable, within reason
        return retry_after is None or retry_after <= MAX_RETRY_DELAY_SECONDS
    if status_code == 503 and retry_after is not None and retry_after > MAX_RETRY_DELAY_SECONDS:
        return False                 # busy for longer than we block for
    if status_code in (408, 504) or status_code >= 500:
        if live and live_call_may_have_completed(status_code, from_api=from_api):
            return False             # may have finished and been billed
        return idempotent
    return False


def backoff_seconds(
        attempt: int,
        *,
        retry_after: float | None = None,
        rng: random.Random | None = None,
) -> float:
    """Delay before the next attempt. ``attempt`` is 0-based.

    A server-supplied ``Retry-After`` wins — it knows when the window actually
    resets, and guessing shorter just burns another rejection. Up to 0.25 s of
    jitter is added on top, within the 20-second cap.
    """
    source = rng or random
    if retry_after is not None and retry_after >= 0:
        jitter = source.uniform(0.0, _RETRY_AFTER_JITTER_SECONDS)
        return min(retry_after + jitter, _MAX_DELAY_SECONDS)
    ceiling = min(_BASE_DELAY_SECONDS * (2 ** attempt), _MAX_DELAY_SECONDS)
    return source.uniform(0.0, ceiling)
