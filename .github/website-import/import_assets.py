#!/usr/bin/env python3
"""Import a fixed set of public website assets and verify their original Git blobs."""

from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
from http.client import IncompleteRead
import json
from pathlib import Path, PurePosixPath
import re
import socket
import sys
import time
from urllib.error import HTTPError, URLError
from urllib.parse import quote, unquote, urljoin, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener


SOURCE_ORIGIN = "https://ibhg-original-site.illinoisbhg-6463.chatgpt.site"
EXPECTED_ASSET_COUNT = 375
MAX_ATTEMPTS = 3
CONCURRENCY = 6
REQUEST_TIMEOUT = 30
TRANSIENT_HTTP_CODES = {408, 429, 500, 502, 503, 504}
SCRIPT_DIRECTORY = Path(__file__).resolve().parent


class AssetError(Exception):
    """An asset cannot be safely or completely imported."""


class TransientAssetError(AssetError):
    """An interrupted transfer may be retried without changing the asset."""


def validate_url(url: str, expected_path: str) -> None:
    """Allow only the known public origin and the exact requested asset path."""
    parsed = urlsplit(url)
    expected = urlsplit(SOURCE_ORIGIN)
    if (
        parsed.scheme != "https"
        or parsed.hostname != expected.hostname
        or parsed.port not in (None, 443)
        or parsed.username is not None
        or parsed.password is not None
        or parsed.query
        or parsed.fragment
        or unquote(parsed.path) != expected_path
    ):
        raise AssetError("Unexpected asset URL")


class AssetRedirectHandler(HTTPRedirectHandler):
    def __init__(self, expected_path: str) -> None:
        super().__init__()
        self.expected_path = expected_path

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        redirected = urljoin(req.full_url, newurl)
        validate_url(redirected, self.expected_path)
        return super().redirect_request(req, fp, code, msg, headers, redirected)


def read_manifest() -> list[dict]:
    document = json.loads((SCRIPT_DIRECTORY / "manifest.json").read_text())
    if document.get("schema") != 1 or document.get("source_origin") != SOURCE_ORIGIN:
        raise AssetError("Unexpected manifest source")
    entries = document.get("files")
    if not isinstance(entries, list) or len(entries) != EXPECTED_ASSET_COUNT:
        raise AssetError("Unexpected manifest asset count")
    paths = set()
    for entry in entries:
        path = entry.get("path", "")
        pure = PurePosixPath(path)
        if (
            not isinstance(path, str)
            or not path.startswith("dist/assets/")
            or pure.is_absolute()
            or ".." in pure.parts
            or str(pure) != path
            or any(character in path for character in ("\\", "?", "#", "\x00"))
            or path in paths
            or entry.get("mode") != "100644"
            or entry.get("encoding") != "base64"
            or not re.fullmatch(r"[0-9a-f]{40}", entry.get("sha", ""))
            or type(entry.get("size")) is not int
            or not 0 < entry["size"] <= 10_000_000
        ):
            raise AssetError("Invalid asset manifest entry")
        paths.add(path)
    return entries


def fetch_once(entry: dict) -> bytes:
    expected_path = "/" + entry["path"].removeprefix("dist/")
    url = SOURCE_ORIGIN + quote(expected_path, safe="/")
    validate_url(url, expected_path)
    request = Request(
        url,
        headers={
            "User-Agent": "IBHG-Verified-Asset-Import/1.0",
            "Accept-Encoding": "identity",
        },
    )
    opener = build_opener(AssetRedirectHandler(expected_path))
    with opener.open(request, timeout=REQUEST_TIMEOUT) as response:
        validate_url(response.geturl(), expected_path)
        if response.status != 200:
            raise AssetError("Unexpected asset response")
        declared_size = response.headers.get("Content-Length")
        if declared_size is not None and int(declared_size) != entry["size"]:
            raise AssetError("Unexpected asset length")
        content = response.read(entry["size"] + 1)
    if len(content) < entry["size"]:
        raise TransientAssetError("Asset transfer ended early")
    if len(content) > entry["size"]:
        raise AssetError("Asset size verification failed")
    digest = hashlib.sha1(
        b"blob " + str(len(content)).encode("ascii") + b"\0" + content,
        usedforsecurity=False,
    ).hexdigest()
    if digest != entry["sha"]:
        raise AssetError("Asset Git blob verification failed")
    return content


def fetch_asset(entry: dict) -> bytes:
    for attempt in range(1, MAX_ATTEMPTS + 1):
        delay = min(2 ** (attempt - 1), 4)
        try:
            return fetch_once(entry)
        except HTTPError as error:
            if error.code not in TRANSIENT_HTTP_CODES or attempt == MAX_ATTEMPTS:
                raise AssetError("Asset request failed") from error
            retry_after = error.headers.get("Retry-After", "")
            if retry_after:
                # Do not retry early when a server requests a longer pause.
                if not retry_after.isdigit() or int(retry_after) > 30:
                    raise AssetError("Server requested a longer retry delay") from error
                delay = max(delay, int(retry_after))
        except (URLError, TimeoutError, socket.timeout, ConnectionError, IncompleteRead, TransientAssetError) as error:
            if attempt == MAX_ATTEMPTS:
                raise AssetError("Asset connection failed") from error
        time.sleep(delay)
    raise AssetError("Asset request failed")


def destination_for(root: Path, entry: dict) -> Path:
    destination = root / entry["path"]
    if not destination.resolve().is_relative_to(root):
        raise AssetError("Asset path escaped the checkout")
    return destination


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify-one", help="Verify only this exact manifest path for a local test")
    parser.add_argument("--destination", type=Path, help="Local test destination; defaults to the checkout")
    args = parser.parse_args()
    try:
        entries = read_manifest()
        if args.verify_one:
            entries = [entry for entry in entries if entry["path"] == args.verify_one]
            if len(entries) != 1:
                raise AssetError("Unknown local test asset")
        root = (args.destination or SCRIPT_DIRECTORY.parents[1]).resolve()
        for entry in entries:
            destination_for(root, entry)
    except (AssetError, KeyError, TypeError, ValueError, OSError):
        print("Asset manifest validation failed.", file=sys.stderr)
        return 1

    finished = 0
    executor = concurrent.futures.ThreadPoolExecutor(max_workers=CONCURRENCY)
    pending = {executor.submit(fetch_asset, entry): entry for entry in entries}
    try:
        for future in concurrent.futures.as_completed(pending):
            entry = pending[future]
            try:
                content = future.result()
                destination = destination_for(root, entry)
                destination.parent.mkdir(parents=True, exist_ok=True)
                destination.write_bytes(content)
                destination.chmod(0o644)
            except Exception:
                print("Failed asset: " + entry["path"], file=sys.stderr)
                for remaining in pending:
                    remaining.cancel()
                return 1
            finished += 1
            if finished % 25 == 0 or finished == len(entries):
                print(f"Verified {finished}/{len(entries)} assets.", flush=True)
    finally:
        executor.shutdown(wait=True, cancel_futures=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
