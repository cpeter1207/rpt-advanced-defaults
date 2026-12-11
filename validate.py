#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Check the factory-defaults v1 catalog's portable data contract."""

import json
import sys
from pathlib import Path

SITE = {
    "radio",
    "rx-audio",
    "rx-signaling",
    "tx-audio",
    "tx-signaling",
    "peer-audio",
    "telemetry-settings",
}
PORT = {"radio", "rx-signaling", "tx-signaling"}


def unique_object(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("duplicate catalog member")
    return result


def section_objects(value, allowed):
    return (
        isinstance(value, dict)
        and bool(value)
        and value.keys() <= allowed
        and all(isinstance(fields, dict) for fields in value.values())
    )


def valid(value):
    if not isinstance(value, dict) or value.keys() != {
        "site", "port", "new_identifier_interval_ms", "courtesy_tones",
    }:
        return False
    profiles = value["port"]
    tones = value["courtesy_tones"]
    interval = value["new_identifier_interval_ms"]
    return (
        section_objects(value["site"], SITE)
        and isinstance(profiles, dict)
        and profiles.keys() == {"simplex", "repeater", "sa818-simplex"}
        and all(section_objects(fields, PORT) for fields in profiles.values())
        and type(interval) is int
        and 0 < interval <= 4_294_967_295
        and isinstance(tones, dict)
        and tones.keys() == {"receiver", "link", "phone", "webrtc"}
        and all(isinstance(tone, str) and tone for tone in tones.values())
    )


if __name__ == "__main__":
    payload = Path(sys.argv[1]).read_bytes()
    if len(payload) > 64 * 1024:
        raise SystemExit("RPT Advanced factory defaults exceed 64 KiB")
    catalog = json.loads(
        payload.decode("utf-8"),
        object_pairs_hook=unique_object,
    )
    if not valid(catalog):
        raise SystemExit("Invalid RPT Advanced factory-defaults v1 catalog")
