import matplotlib.pyplot as plt
from collections import deque

from devops_monitor.storage.database import get_api_metrics


def start_api_graph():
    plt.ion()

    figure, axis = plt.subplots()

    while plt.fignum_exists(figure.number):
        history = get_api_metrics(limit=60)

        timestamps = deque(maxlen=60)
        response_times = deque(maxlen=60)

        for index, row in enumerate(history):
            _, _, _, response_time, _ = row

            timestamps.append(index)
            response_times.append(response_time)

        axis.clear()

        if response_times:
            axis.plot(
                timestamps,
                response_times,
                label="Response Time",
            )

        axis.set_xlabel("Samples")
        axis.set_ylabel("Response Time (ms)")
        axis.set_title("DevOps Monitor - API Response Time")
        axis.legend()
        axis.grid(True)

        figure.canvas.draw()
        figure.canvas.flush_events()

        plt.pause(1)

    plt.close(figure)