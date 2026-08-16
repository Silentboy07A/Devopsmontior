from devops_monitor.collectors.system import get_system_metrics
from devops_monitor.storage.database import (
    initialize_database,
    save_metrics,
    get_metrics,
    save_api_metrics,
    get_api_metrics,
)

def test_system_metrics():
    metrics = get_system_metrics()

    assert "cpu" in metrics
    assert "memory" in metrics
    assert "disk" in metrics

    assert 0 <= metrics["cpu"] <= 100
    assert 0 <= metrics["memory"] <= 100
    assert 0 <= metrics["disk"] <= 100

def test_api_database(tmp_path, monkeypatch):
    database_path = tmp_path / "test.db"

    monkeypatch.setattr(
        "devops_monitor.storage.database.DB_PATH",
        database_path,
    )

    initialize_database()

    save_api_metrics(
        "https://example.com",
        200,
        150.5,
        True,
    )

    rows = get_api_metrics()

    assert len(rows) == 1
    assert rows[0][1] == "https://example.com"
    assert rows[0][2] == 200
    assert rows[0][3] == 150.5
    assert rows[0][4] == 1