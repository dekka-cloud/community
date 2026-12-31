import csv
import subprocess
import sys
import time
from pathlib import Path
from urllib.parse import quote

API = "https://api.placesgh.dev/v1"
ROUNDS = 8
SECONDS_BETWEEN_REQUESTS = 1.1

POINTS = [
    "5.6037,-0.1870",
    "6.6920,-1.6230",
    "9.4008,-0.8393",
    "5.1053,-1.2466",
    "4.9016,-1.7831",
    "6.6110,0.4708",
    "7.3399,-2.3268",
    "10.7856,-0.8514",
]
PLACE_NAMES = ["prempeh", "ecobank", "korle bu", "melcom", "achimota", "wesley", "ridge", "legon"]
TOWN_NAMES = ["tema", "kumasi", "tamale", "ho", "wa", "sunyani", "takoradi", "bolgatanga"]

FIELDS = ["round", "endpoint", "status", "connect_ms", "setup_ms", "wait_ms", "download_ms", "total_ms", "bytes"]
CURL_FORMAT = "%{http_code} %{time_connect} %{time_namelookup} %{time_appconnect} %{time_starttransfer} %{time_total} %{size_download}"


def requests_for(index):
    point = POINTS[index]
    lat, lng = point.split(",")
    return {
        "places near, 50 km": f"/places?near={point}&radius=50000&limit=50",
        "places by name": f"/places?q={quote(PLACE_NAMES[index])}",
        "places list": "/places?limit=50",
        "hospitals": "/hospitals",
        "schools shs": "/schools?level=shs",
        "districts": "/districts",
        "atms near": f"/atms?near={point}",
        "localities by name": f"/localities?q={quote(TOWN_NAMES[index])}",
        "categories": "/categories",
        "where": f"/where?lat={lat}&lng={lng}",
        "stats": "/stats",
        "regions": "/regions",
    }


def measure(path):
    result = subprocess.run(
        ["curl", "-s", "-m", "20", "-o", "/dev/null", "-w", CURL_FORMAT, API + path], capture_output=True, text=True
    )
    status, connect, lookup, setup, first_byte, total, size = result.stdout.split()
    to_ms = lambda seconds: round(float(seconds) * 1000)
    return {
        "status": int(status),
        "connect_ms": to_ms(float(connect) - float(lookup)),
        "setup_ms": to_ms(setup),
        "wait_ms": to_ms(float(first_byte) - float(setup)),
        "download_ms": to_ms(float(total) - float(first_byte)),
        "total_ms": to_ms(total),
        "bytes": int(size),
    }


def main():
    output = Path(sys.argv[1])
    with output.open("w", newline="") as file:
        writer = csv.DictWriter(file, FIELDS)
        writer.writeheader()
        for index in range(ROUNDS):
            for endpoint, path in requests_for(index).items():
                started = time.monotonic()
                writer.writerow({"round": index + 1, "endpoint": endpoint, **measure(path)})
                file.flush()
                time.sleep(max(0, SECONDS_BETWEEN_REQUESTS - (time.monotonic() - started)))


main()
