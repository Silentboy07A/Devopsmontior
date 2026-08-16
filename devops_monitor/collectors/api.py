import time

import requests


def check_api(url, timeout=5):
    start_time = time.perf_counter()

    try:
        response = requests.get(url, timeout=timeout)

        response_time = (time.perf_counter() - start_time) * 1000

        return {
            "url": url,
            "status_code": response.status_code,
            "response_time_ms": round(response_time, 2),
            "healthy": response.ok,
        }

    except requests.RequestException as error:
        response_time = (time.perf_counter() - start_time) * 1000

        return {
            "url": url,
            "status_code": None,
            "response_time_ms": round(response_time, 2),
            "healthy": False,
            "error": str(error),
        }