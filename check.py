"""Check the reviewed provider configuration without network access or secrets."""

import json
import re
from pathlib import Path


def unique_fields(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError("Duplicate manifest field")
    return dict(pairs)


raw = Path(__file__).with_name("plugin.json").read_bytes()
if len(raw) > 16384 or b"\r" in raw:
    raise ValueError("Expected at most 16 KiB and LF line endings")
manifest = json.loads(raw.decode("utf-8"), object_pairs_hook=unique_fields)
version = manifest.pop("version")
if not re.fullmatch(r"(0|[1-9][0-9]{0,8})(\.(0|[1-9][0-9]{0,8})){2}", version):
    raise ValueError("Invalid release version")

# Require a visible review of changes to endpoints, scopes and identity rules.
reviewed = {
    "api_version": "evenrel.plugin.v1",
    "id": "evenrel.github",
    "name": "GitHub",
    "capability": "evenrel.user.authentication.v1",
    "protocol": "oauth2",
    "pkce": "S256",
    "authorization_endpoint": "https://github.com/login/oauth/authorize",
    "token_endpoint": "https://github.com/login/oauth/access_token",
    "user_endpoint": "https://api.github.com/user",
    "emails_endpoint": "https://api.github.com/user/emails",
    "subject_field": "id",
    "scopes": [
        "read:user",
        "user:email"
    ],
    "allowed_hosts": [
        "github.com",
        "api.github.com"
    ]
}
if manifest != reviewed:
    raise ValueError("The plugin differs from the reviewed provider configuration")
