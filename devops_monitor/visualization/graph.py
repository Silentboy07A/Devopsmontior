import matplotlib.pyplot as plt
from collections import deque

from devops_monitor.collectors.system import get_system_metrics
from devops_monitor.storage.database import (
    initialize_database,
    save_metrics,
    get_metrics,
)


def start_live_graph():
    initialize_database()

    history = get_metrics(limit=60)

    timestamps = deque(maxlen=60)
    cpu_values = deque(maxlen=60)
    memory_values = deque(maxlen=60)
    disk_values = deque(maxlen=60)

    # Load previously stored metrics
    for index, row in enumerate(history):
        timestamp, cpu, memory, disk = row

        timestamps.append(index)
        cpu_values.append(cpu)
        memory_values.append(memory)
        disk_values.append(disk)

    plt.ion()

    figure, axis = plt.subplots()

    while True:
        metrics = get_system_metrics()

        # Save current metrics to SQLite
        save_metrics(
            metrics["cpu"],
            metrics["memory"],
            metrics["disk"],
        )

        # Add current metrics to graph
        next_timestamp = timestamps[-1] + 1 if timestamps else 0

        timestamps.append(next_timestamp)
        cpu_values.append(metrics["cpu"])
        memory_values.append(metrics["memory"])
        disk_values.append(metrics["disk"])

        # Redraw graph
        axis.clear()

        axis.plot(timestamps, cpu_values, label="CPU")
        axis.plot(timestamps, memory_values, label="Memory")
        axis.plot(timestamps, disk_values, label="Disk")

        axis.set_ylim(0, 100)
        axis.set_xlabel("Samples")
        axis.set_ylabel("Usage (%)")
        axis.set_title("DevOps Monitor - Historical Metrics")
        axis.legend()
        axis.grid(True)

        figure.canvas.draw()
        figure.canvas.flush_events()

        plt.pause(0.01)