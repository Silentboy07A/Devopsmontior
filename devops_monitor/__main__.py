import sys
import time
import threading

from devops_monitor.collectors.api import check_api
from devops_monitor.collectors.system import get_system_metrics
from devops_monitor.storage.database import save_api_metrics
from devops_monitor.visualization.graph import start_live_graph
from devops_monitor.visualization.api_graph import start_api_graph


def system_command():
    metrics = get_system_metrics()

    print("DevOps Monitor")
    print("==============")
    print(f"CPU:     {metrics['cpu']}%")
    print(f"Memory:  {metrics['memory']}%")
    print(f"Disk:    {metrics['disk']}%")
    print()
    print("Starting live monitoring...")

    start_live_graph()


def print_api_result(result):
    print(
        f"Status: {result['status_code']} | "
        f"Response: {result['response_time_ms']} ms | "
        f"Health: {'HEALTHY' if result['healthy'] else 'UNHEALTHY'}"
    )

    if "error" in result:
        print(f"Error: {result['error']}")


def api_command(url, watch=False, interval=5, graph=False):

    # Single API check
    if not watch:
        result = check_api(url)

        save_api_metrics(
            result["url"],
            result["status_code"],
            result["response_time_ms"],
            result["healthy"],
        )

        print("DevOps Monitor - API Check")
        print("==========================")
        print(f"URL:            {result['url']}")
        print(f"Status:         {result['status_code']}")
        print(f"Response time:  {result['response_time_ms']} ms")
        print(
            f"Health:         "
            f"{'HEALTHY' if result['healthy'] else 'UNHEALTHY'}"
        )

        if "error" in result:
            print(f"Error:          {result['error']}")

        return

    # Continuous API monitoring
    print("DevOps Monitor - API Watch")
    print("==========================")
    print(f"URL: {url}")
    print(f"Interval: {interval} seconds")
    print()
    print("Press Ctrl+C to stop.")
    print()

    # Start graph in background
    if graph:
        graph_thread = threading.Thread(
            target=start_api_graph,
            daemon=True,
        )
        graph_thread.start()

    try:
        while True:
            result = check_api(url)

            save_api_metrics(
                result["url"],
                result["status_code"],
                result["response_time_ms"],
                result["healthy"],
            )

            print_api_result(result)

            time.sleep(interval)

    except KeyboardInterrupt:
        print("\nAPI monitoring stopped.")


def main():
    if len(sys.argv) >= 2 and sys.argv[1] == "api":

        if len(sys.argv) < 3:
            print(
                "Usage: "
                "python -m devops_monitor api <url> "
                "[--watch] [--graph]"
            )
            return

        url = sys.argv[2]

        watch = "--watch" in sys.argv
        graph = "--graph" in sys.argv

        api_command(
            url,
            watch=watch,
            graph=graph,
        )

    else:
        system_command()


if __name__ == "__main__":
    main()