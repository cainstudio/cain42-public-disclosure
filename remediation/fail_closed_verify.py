#!/usr/bin/env python3
"""Fail-closed evidence verifier (remediation prototype).

This verifier exists because the record-level verifier accepted a fully
self-consistent forgery (T6, 2026-12-07).  It is deliberately stricter than the
published verifier:

  * a signature is mandatory, not optional;
  * keys are loaded only from a trust root supplied by the caller, never from
    the bundle under test;
  * every payload file must be listed exactly once, with no extra files,
    symlinks, duplicate entries or path traversal;
  * the manifest, Merkle root, INDEX and signature payload must agree;
  * a scientific-claim verdict additionally requires an ALLOWED seal whose
    SHA-256 is anchored in the external trust root, an external RFC 3161-style
    timestamp commitment, and at least one signature from a key marked
    independent in the trust root.

It does not execute the experiment.  It cannot prove a scientific claim is
true.  It can refuse to return a successful claim verdict for an untrusted
bundle, which is the property the original verifier lacked.

Exit codes: 0 PASS, 1 FAIL, 2 BLOCKED (missing dependency/input).
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import json
import os
import sys
from pathlib import Path
from typing import Any

try:
    from cryptography.exceptions import InvalidSignature
    from cryptography.hazmat.primitives.asymmetric import ed25519
except Exception:  # pragma: no cover
    print("BLOCKED: the 'cryptography' package is required", file=sys.stderr)
    raise SystemExit(2)

PAYLOAD_DOMAIN = "cain42.evidence.bundle.v1"
ENVELOPE = {"MANIFEST.sha256", "MERKLE_ROOT.txt", "INDEX.json", "SIGNATURES.json"}


def canonical_json(obj: Any) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode()


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def merkle_hexscheme(hashes: list[str]) -> str:
    if not hashes:
        return sha256_bytes(b"")
    level = list(hashes)
    while len(level) > 1:
        if len(level) % 2:
            level.append(level[-1])
        level = [sha256_bytes((level[i] + level[i + 1]).encode()) for i in range(0, len(level), 2)]
    return level[0]


def safe_relpath(name: str) -> bool:
    if not name or name.startswith("/") or name.startswith("\\"):
        return False
    parts = Path(name).parts
    return ".." not in parts and "" not in parts


class Checker:
    def __init__(self) -> None:
        self.checks: list[dict[str, Any]] = []
        self.failed = False

    def check(self, name: str, ok: bool, detail: str = "") -> bool:
        self.checks.append({"check": name, "ok": bool(ok), "detail": detail})
        if not ok:
            self.failed = True
        return ok

    def result(self) -> dict[str, Any]:
        return {
            "schema": "cain42.remediation.fail_closed_verify.v1",
            "status": "FAIL" if self.failed else "PASS",
            "checks": self.checks,
            "note": (
                "PASS means the bundle is internally consistent AND signed by an "
                "externally pinned key under this verifier's policy. It is not "
                "scientific truth and not independent replication."
            ),
        }


def load_json(path: Path) -> Any:
    return json.loads(path.read_text())


def verify(bundle: Path, trust_root_path: Path, mode: str) -> dict[str, Any]:
    c = Checker()
    bundle = bundle.resolve()
    trust_root_path = trust_root_path.resolve()

    if not c.check("bundle_exists", bundle.is_dir(), str(bundle)):
        return c.result()

    # 1. The trust root must not live inside the bundle it judges.
    inside = False
    try:
        trust_root_path.relative_to(bundle)
        inside = True
    except ValueError:
        pass
    c.check("trust_root_outside_bundle", not inside,
            "trust root is inside the bundle under test; attacker-controlled" if inside else str(trust_root_path))
    if inside:
        return c.result()

    try:
        trust = load_json(trust_root_path)
    except Exception as exc:  # noqa: BLE001
        c.check("trust_root_parse", False, f"{type(exc).__name__}: {exc}")
        return c.result()
    c.check("trust_root_parse", True)
    keys = trust.get("keys", {})
    c.check("trust_root_has_keys", isinstance(keys, dict) and bool(keys), f"{len(keys)} keys")

    # 2. No symlinks anywhere: they can smuggle files past a path check.
    symlinks = [str(p.relative_to(bundle)) for p in bundle.rglob("*") if p.is_symlink()]
    c.check("no_symlinks", not symlinks, str(symlinks))

    for required in ("MANIFEST.sha256", "MERKLE_ROOT.txt", "INDEX.json", "SIGNATURES.json"):
        if not c.check(f"required:{required}", (bundle / required).is_file(), required):
            return c.result()

    # 3. Strict manifest parsing.
    entries: list[tuple[str, str]] = []
    seen: set[str] = set()
    bad: list[str] = []
    dup: list[str] = []
    traversal: list[str] = []
    for lineno, raw in enumerate((bundle / "MANIFEST.sha256").read_text().splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split("  ", 1)
        if len(parts) != 2 or len(parts[0]) != 64:
            bad.append(f"line {lineno}")
            continue
        try:
            int(parts[0], 16)
        except ValueError:
            bad.append(f"line {lineno}: non-hex")
            continue
        if not safe_relpath(parts[1]):
            traversal.append(parts[1])
            continue
        if parts[1] in seen:
            dup.append(parts[1])
            continue
        seen.add(parts[1])
        entries.append((parts[0], parts[1]))
    c.check("manifest_wellformed", not bad, str(bad))
    c.check("manifest_no_duplicates", not dup, str(dup))
    c.check("manifest_no_path_traversal", not traversal, str(traversal))
    c.check("manifest_not_empty", bool(entries), f"{len(entries)} entries")

    # 4. Every listed file exists and hashes correctly.
    missing, mismatched = [], []
    for digest, name in entries:
        path = bundle / name
        if not path.is_file():
            missing.append(name)
        elif sha256_file(path) != digest:
            mismatched.append(name)
    c.check("listed_files_present", not missing, str(missing))
    c.check("listed_hashes_match", not mismatched, str(mismatched))

    # 5. No unlisted payload file.  The seal is checked separately below and is
    #    not allowed to hide other files.
    listed = {n for _, n in entries}
    extra = []
    for p in bundle.rglob("*"):
        if not p.is_file():
            continue
        rel = str(p.relative_to(bundle))
        if rel in listed or rel in ENVELOPE:
            continue
        if p.name.endswith("OMEGA_SEAL.json"):
            continue
        if "__pycache__" in p.parts or p.suffix == ".pyc":
            continue
        extra.append(rel)
    c.check("no_unlisted_payload_files", not extra, str(sorted(extra)))

    # 6. Merkle root and INDEX must agree with the manifest.
    leaf_hashes = [h for h, _ in entries]
    computed = merkle_hexscheme(leaf_hashes)
    claimed = (bundle / "MERKLE_ROOT.txt").read_text().strip().lower()
    c.check("merkle_root_matches_manifest", computed == claimed, f"computed={computed} claimed={claimed}")

    try:
        index = load_json(bundle / "INDEX.json")
    except Exception as exc:  # noqa: BLE001
        c.check("index_parse", False, f"{type(exc).__name__}: {exc}")
        return c.result()
    c.check("index_parse", True)
    c.check("index_merkle_matches", index.get("merkle_root") == computed,
            f"index={index.get('merkle_root')} computed={computed}")
    c.check("index_files_exact", set(index.get("files", [])) == listed,
            f"index-only={sorted(set(index.get('files', [])) - listed)} manifest-only={sorted(listed - set(index.get('files', [])))}")
    c.check("index_record_hashes_exact", index.get("record_hashes") == {n: h for h, n in entries},
            "index record_hashes differ from manifest")
    experiment_id = index.get("experiment_id")
    c.check("index_experiment_id", bool(experiment_id), str(experiment_id))
    c.check("experiment_allowed", experiment_id in set(trust.get("allowed_experiments", [])),
            f"{experiment_id!r} in trust root allow-list")

    # 7. Signature is mandatory and the key must be pinned outside the bundle.
    try:
        sig = load_json(bundle / "SIGNATURES.json")
    except Exception as exc:  # noqa: BLE001
        c.check("signature_parse", False, f"{type(exc).__name__}: {exc}")
        return c.result()
    c.check("signature_parse", True)
    key_id = sig.get("key_id")
    meta = keys.get(key_id)
    c.check("signature_key_pinned_out_of_bundle", meta is not None, f"key_id={key_id!r}")
    if meta is None:
        return c.result()
    c.check("signature_key_active", meta.get("status", "active") == "active" and not meta.get("revoked"),
            f"status={meta.get('status')!r}")
    payload = {
        "domain": PAYLOAD_DOMAIN,
        "experiment_id": experiment_id,
        "merkle_root": computed,
        "index_sha256": sha256_file(bundle / "INDEX.json"),
    }
    # The signature document may declare its own payload. If it does, it must
    # equal the payload recomputed here. This blocks a signed-but-different set.
    declared = sig.get("payload")
    c.check("signature_payload_equals_recomputed", declared == payload,
            "declared payload differs from recomputed manifest/index root")
    try:
        pub = ed25519.Ed25519PublicKey.from_public_bytes(base64.b64decode(meta["public_key_b64"], validate=True))
        pub.verify(base64.b64decode(sig["signature_b64"], validate=True), canonical_json(payload))
        c.check("signature_valid", True, "Ed25519 over recomputed payload")
    except (InvalidSignature, Exception) as exc:  # noqa: BLE001
        c.check("signature_valid", False, f"{type(exc).__name__}: {exc}")

    # 8. Seal handling.  In scientific mode the seal must be ALLOWED and its
    #    exact bytes must be anchored outside the bundle.
    seals = sorted(bundle.glob("*OMEGA_SEAL.json"))
    c.check("seal_present", bool(seals), f"{len(seals)} seal file(s)")
    if seals:
        seal = load_json(seals[0])
        c.check("seal_root_matches_manifest", seal.get("bundle_merkle_root") == computed,
                f"seal={seal.get('bundle_merkle_root')} computed={computed}")
        c.check("seal_verdict_allowed", seal.get("verdict") == "ALLOWED", str(seal.get("verdict")))
        if mode == "scientific":
            anchored = trust.get("anchored_seals", {}).get(seals[0].name)
            c.check("seal_bytes_anchored_externally", anchored == sha256_file(seals[0]),
                    f"anchor={anchored} actual={sha256_file(seals[0])}")

    # 9. Scientific-claim mode: independent signature + external timestamp.
    if mode == "scientific":
        independent = [
            kid for kid, m in keys.items()
            if m.get("independent") is True and m.get("status", "active") == "active"
        ]
        c.check("independent_key_present_in_trust_root", bool(independent), str(independent))
        signer_independent = bool(meta.get("independent")) if meta else False
        c.check("signature_from_independent_key", signer_independent,
                f"signer={key_id!r} independent={signer_independent}")
        anchor = trust.get("timestamp_anchor", {})
        c.check("external_timestamp_present", bool(anchor.get("tsa") and anchor.get("token_sha256")),
                "scientific claims require an external RFC 3161 token recorded in the trust root")
        c.check("external_timestamp_binds_merkle", anchor.get("merkle_root") == computed,
                f"anchor merkle={anchor.get('merkle_root')} computed={computed}")
    else:
        c.check("mode_is_artifact_integrity", True, "scientific-claim gates not requested")

    return c.result()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("bundle", type=Path)
    ap.add_argument("--trust-root", type=Path, required=True)
    ap.add_argument("--mode", choices=("artifact", "scientific"), default="artifact")
    ap.add_argument("--json-out", type=Path)
    args = ap.parse_args()
    result = verify(args.bundle, args.trust_root, args.mode)
    text = json.dumps(result, indent=1)
    print(text)
    if args.json_out:
        args.json_out.write_text(text + "\n")
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
