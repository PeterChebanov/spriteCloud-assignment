from collections.abc import Mapping

MASK = "***"

# Compared after normalisation: lower case, without "-" and "_" ("accessToken", "access_token").
SENSITIVE_KEYS = frozenset(
    {"password", "token", "accesstoken", "refreshtoken", "authorization", "cookie", "setcookie"}
)


def mask_secrets(value: object) -> object:
    if isinstance(value, Mapping):
        return {
            key: MASK if _is_sensitive(str(key)) else mask_secrets(item)
            for key, item in value.items()
        }
    if isinstance(value, list):
        return [mask_secrets(item) for item in value]
    return value


def _is_sensitive(key: str) -> bool:
    return key.lower().replace("-", "").replace("_", "") in SENSITIVE_KEYS
