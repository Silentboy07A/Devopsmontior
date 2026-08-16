from devops_monitor.collectors.api import check_api


def test_api_success():
    result = check_api("https://httpbin.org/get")

    assert result["status_code"] == 200
    assert result["healthy"] is True
    assert result["response_time_ms"] >= 0


def test_api_failure():
    result = check_api(
        "https://this-domain-should-not-exist-12345.com"
    )

    assert result["status_code"] is None
    assert result["healthy"] is False
    assert result["response_time_ms"] >= 0
    assert "error" in result