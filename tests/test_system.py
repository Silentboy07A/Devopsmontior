from devops_monitor.collectors.system import get_system_metrics


def test_system_metrics():
    metrics = get_system_metrics()

    assert "cpu" in metrics
    assert "memory" in metrics
    assert "disk" in metrics

    assert 0 <= metrics["cpu"] <= 100
    assert 0 <= metrics["memory"] <= 100
    assert 0 <= metrics["disk"] <= 100