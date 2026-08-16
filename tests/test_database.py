from devops_monitor.storage.database import (
    initialize_database,
    save_metrics,
    get_metrics,
)


def test_database_metrics(tmp_path, monkeypatch):
    database_path = tmp_path / "test.db"
    monkeypatch.setattr(
        "devops_monitor.storage.database.DB_PATH",
        database_path,
    )

    initialize_database()

    save_metrics(25.5, 46.2, 39.5)

    rows = get_metrics()

    assert len(rows) == 1
    assert rows[0][1] == 25.5
    assert rows[0][2] == 46.2
    assert rows[0][3] == 39.5