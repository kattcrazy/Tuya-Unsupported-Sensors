"""Tests for Tuya token lifetime parsing and invalid-token detection."""

from custom_components.tuya_unsupported_sensors.tuya_api import (
    DEFAULT_TOKEN_EXPIRE_SECONDS,
    TuyaAPIClient,
)


def test_token_expire_seconds_prefers_expire_time() -> None:
    """Official Tuya token responses use expire_time, including as a string."""
    assert TuyaAPIClient._token_expire_seconds({"expire_time": 7200}) == 7200
    assert TuyaAPIClient._token_expire_seconds({"expire_time": "3600"}) == 3600


def test_token_expire_seconds_falls_back() -> None:
    """Older keys and missing values still produce a usable lifetime."""
    assert TuyaAPIClient._token_expire_seconds({"expire": 1800}) == 1800
    assert TuyaAPIClient._token_expire_seconds({"expires_in": 900}) == 900
    assert TuyaAPIClient._token_expire_seconds({}) == DEFAULT_TOKEN_EXPIRE_SECONDS
    assert TuyaAPIClient._token_expire_seconds({"expire_time": "nope"}) == DEFAULT_TOKEN_EXPIRE_SECONDS
    assert TuyaAPIClient._token_expire_seconds({"expire_time": 0}) == DEFAULT_TOKEN_EXPIRE_SECONDS


def test_token_invalid_error_codes() -> None:
    """Known Tuya token error codes are treated as refreshable failures."""
    client = TuyaAPIClient("id", "secret", "eu")
    assert client._is_token_invalid_error(
        {"success": False, "code": 1010, "msg": "token is expired"}
    )
    assert client._is_token_invalid_error(
        {"success": False, "code": "1011", "msg": "token invalid"}
    )
    assert not client._is_token_invalid_error(
        {"success": False, "code": 1004, "msg": "sign invalid"}
    )
    assert not client._is_token_invalid_error({"success": True, "result": {}})
