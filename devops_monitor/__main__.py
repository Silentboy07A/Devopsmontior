from devops_monitor.collectors.system import get_system_metrics
from devops_monitor.visualization.graph import start_live_graph


def main():
    metrics = get_system_metrics()

    print("DevOps Monitor")
    print("==============")
    print(f"CPU:     {metrics['cpu']}%")
    print(f"Memory:  {metrics['memory']}%")
    print(f"Disk:    {metrics['disk']}%")
    print()
    print("Starting live monitoring...")

    start_live_graph()


if __name__ == "__main__":
    main()