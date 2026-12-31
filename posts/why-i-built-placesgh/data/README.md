# Speed test data

The scripts and results behind the speed tests in the post.

## London

| | First run | Second run |
| --- | --- | --- |
| Date | 29 December 2026 | 30 December 2026 |
| Finished at about | 15:53 GMT | 11:31 GMT |
| Network | Home Wi-Fi | Home Wi-Fi |
| Raw results | `london-2026-12-29.csv` | `london-2026-12-30.csv` |
| Median | 544 ms | 528 ms |
| 95% finished within | 664 ms | 733 ms |
| Slowest | 928 ms | 739 ms |

Both runs used `timing.py` on the same Mac laptop, with curl 8.7.1. It sends 12 kinds of request, 8 times each, one at a time, with a new connection for each and no API key.

To run it yourself, you need Python 3 and curl. It takes about two minutes:

```bash
python3 timing.py results.csv
```

Each row in the results is one request. Times are in milliseconds.

| Column | Meaning |
| --- | --- |
| `connect_ms` | Opening the network connection |
| `setup_ms` | Everything before the request is sent: finding the address, connecting and securing the connection |
| `wait_ms` | Waiting for the first part of the answer |
| `download_ms` | Receiving the rest of the answer |
| `total_ms` | The whole request |
| `bytes` | Size of the answer |

"95% finished within" is the 92nd fastest of the 96 requests.

## Ghana

A friend ran these tests on 29 December 2026 from a Mac on home Wi-Fi, probably in or near Accra. We have the summary from their report, but not the time of each request or their original scripts. The two scripts here follow the method in the report, so you can run the same kind of test.

### 96 requests, one at a time

Run between 12:18 and 12:21 GMT, with 12 kinds of request sent 8 times each, a new connection for each and no API key. The same few minutes included a second round with an API key, which isn't in the post. `timing.py` follows the same steps, but some search terms may differ.

| | Result |
| --- | ---: |
| Worked | 96 of 96 |
| Median | 102 ms |
| 95% finished within | 267 ms |
| Slowest | 1,253 ms |
| Median time to open a secure connection | 48 ms |

### 1,000 requests in bursts

Run between 12:46 and 12:50 GMT, with an even mix of 10 kinds of request, connections already open, compressed answers and one free API key.

| Requests at once | Requests sent | Answers per second | Median | 95% finished within | Slowest |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 100 | 21 | 37 ms | 130 ms | 348 ms |
| 5 | 150 | 71 | 65 ms | 156 ms | 173 ms |
| 10 | 250 | 85 | 103 ms | 248 ms | 421 ms |
| 25 | 250 | 82 | 263 ms | 518 ms | 941 ms |
| 50 | 250 | 88 | 539 ms | 907 ms | 1,538 ms |

`bursts.py` sends the same burst sizes. The report doesn't list its 10 kinds of request, so the ones in the script are our choice. It waits a minute between bursts to stay within the free key's limit of 300 requests a minute, and takes about five minutes:

```bash
PLACESGH_API_KEY=your-key python3 bursts.py results.csv
```

Your numbers will differ with your location, network and the time of day.
