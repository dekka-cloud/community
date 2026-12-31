import csv
import os
import statistics
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from http.client import HTTPConnection, HTTPException, HTTPSConnection
from pathlib import Path
from queue import Empty, Queue
from urllib.parse import urlsplit

API = urlsplit(os.environ.get("PLACESGH_API_URL", "https://api.placesgh.dev"))
API_KEY = os.environ.get("PLACESGH_API_KEY")
BURSTS = [(1, 100), (5, 150), (10, 250), (25, 250), (50, 250)]
SECONDS_BETWEEN_BURSTS = 61
FIELDS = ["at_once", "path", "status", "started_ms", "total_ms", "bytes"]
PATHS = [
    "/v1/places?near=5.6037,-0.1870&radius=50000&limit=50",
    "/v1/places?q=prempeh",
    "/v1/places?limit=50",
    "/v1/hospitals",
    "/v1/schools?level=shs",
    "/v1/districts",
    "/v1/atms?near=5.6037,-0.1870",
    "/v1/categories",
    "/v1/where?lat=5.6037&lng=-0.1870",
    "/v1/regions",
]


def open_connection(_):
    connection_type = HTTPSConnection if API.scheme == "https" else HTTPConnection
    connection = connection_type(API.hostname, API.port, timeout=20)
    connection.connect()
    return connection


def send(connection, path):
    connection.request("GET", path, headers={"X-API-Key": API_KEY, "Accept-Encoding": "gzip"})
    response = connection.getresponse()
    return response.status, len(response.read())


def work(connection, queue, at_once, burst_started):
    rows = []
    while True:
        try:
            path = queue.get_nowait()
        except Empty:
            connection.close()
            return rows
        started = time.perf_counter()
        try:
            status, size = send(connection, path)
        except (OSError, HTTPException):
            connection.close()
            status, size = 0, 0
        finished = time.perf_counter()
        rows.append(
            {
                "at_once": at_once,
                "path": path,
                "status": status,
                "started_ms": round((started - burst_started) * 1000),
                "total_ms": round((finished - started) * 1000),
                "bytes": size,
            }
        )


def run_burst(at_once, count):
    queue = Queue()
    for index in range(count):
        queue.put(PATHS[index % len(PATHS)])
    with ThreadPoolExecutor(at_once) as pool:
        connections = list(pool.map(open_connection, range(at_once)))
        started = time.perf_counter()
        jobs = [pool.submit(work, connection, queue, at_once, started) for connection in connections]
        rows = [row for job in jobs for row in job.result()]
        seconds = time.perf_counter() - started
    return rows, seconds


def describe(at_once, rows, seconds):
    times = sorted(row["total_ms"] for row in rows)
    worked = sum(row["status"] == 200 for row in rows)
    within = times[-(-95 * len(times) // 100) - 1]
    print(
        f"{at_once} at once: {worked} of {len(rows)} worked, {len(rows) / seconds:.0f} a second, "
        f"median {statistics.median(times):.0f} ms, 95% within {within} ms, slowest {times[-1]} ms"
    )


def main():
    if not API_KEY:
        sys.exit("Set PLACESGH_API_KEY to a free key first.")
    with Path(sys.argv[1]).open("w", newline="") as file:
        writer = csv.DictWriter(file, FIELDS)
        writer.writeheader()
        for index, (at_once, count) in enumerate(BURSTS):
            if index:
                time.sleep(SECONDS_BETWEEN_BURSTS)
            rows, seconds = run_burst(at_once, count)
            writer.writerows(rows)
            file.flush()
            describe(at_once, rows, seconds)


if __name__ == "__main__":
    main()
