---
title: Why I built PlacesGH and host it in Ghana
summary: I needed an API for schools and churches in Ghana and couldn't find one, so I built PlacesGH. Here is how its search works, what it runs on in Accra, and how it performed when we tested it from Ghana and London.
kind: story
author:
  name: Albert Dugba
  github: albertdugba
published: 2026-12-31
language: en
ai: I wrote the first draft. AI tools helped write and polish some sections and ran the London test.
ties: Paying Dekka customer, and a friend of someone on the team.
---

I built [PlacesGH](https://placesgh.dev) because an app I was working on for the Ghanaian market needed schools and churches. After a lot of research, I couldn't find an API that had the data I was looking for.

So I decided to build one.

Along the way, it became clear that other places were hard to find too. Pharmacies, hospitals and tourist sites went in next. Today PlacesGH is a free, open API with over 21,000 places in Ghana.

Most of the data comes from [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors. The rest comes mainly from [Overture Maps](https://overturemaps.org) and the Ministry of Health's [facility list](https://data.gov.gh/dataset/health-facility-ghana).

## How PlacesGH handles a search

Search for "Prempeh" across [all places](https://api.placesgh.dev/v1/places?q=prempeh) and you get a college, a library, a post office and a museum. The first decision is how much of that the application can narrow down before anyone starts typing. A school registration form already knows which category to search, so it can use `/schools` instead of `/places`.

```bash
curl "https://api.placesgh.dev/v1/schools?q=prempeh"
```

That query returns Prempeh College and Prempeh College Basic School. Each result includes a district and coordinates, so the app can give the user enough context to choose between them.

The more interesting problem is what happens when someone searches for a name that doesn't appear in the database exactly as they typed it.

For schools, PlacesGH searches both the original query and an expanded version of common abbreviations. A search containing `JHS`, for example, can match a record that uses `Junior High School`. PostgreSQL's `pg_trgm` extension also finds and ranks similar names when the spelling differs, so "prempeh colege" still returns the same two schools.

Churches need a different approach. Consider [a search for "PCG Osu"](https://api.placesgh.dev/v1/churches?q=PCG%20Osu). Someone who types that may know the denomination and the neighbourhood without knowing the congregation's full name.

PlacesGH recognises `PCG` as the Presbyterian Church of Ghana and checks `Osu` against the church's name, neighbourhood, town and district. The [area matching code](https://github.com/albertdugba/placesgh/blob/c3b8f099f348ab8ae6d964b624a5ab410f0bc54a/apps/api/src/modules/places/name-search.ts) looks for the start of a word, because a simple substring search would also find "osu" at the end of "Afosu". It isn't perfect. "Osudoku" starts with "Osu" too, so a church in Shai-Osudoku also appears, below the ones in Osu.

Handling these rules in the API gives each application the same search behaviour, even when its interface is just a text field.

## Why it runs in Ghana

PlacesGH is made for developers building in Ghana and the people who use their apps. Hosting the API in Accra puts the service closer to those users.

[Dekka](https://dekka.cloud) made that choice practical. The API and database could run together in Accra while the project kept its GitHub deployment workflow and the PostgreSQL extensions its search relies on.

At the time of the test, the three services in the Dekka project were set to a combined 832 MiB of memory. Dekka can grow and shrink the API with use, so its row shows the configured size.

| Service | What it does | Size |
| --- | --- | --- |
| Node.js and Hono | Receives requests and sends back answers | 0.5 vCPU, 512 MiB |
| PostgreSQL 16 with PostGIS and `pg_trgm` | Stores the places, searches names and finds what's nearby | 256 MiB, 1 GiB of storage |
| Redis 7.4 | Counts requests for the rate limits | 64 MiB |

When a change reaches the main branch on GitHub, Dekka builds it and puts it live.

## Ghana and London

On 29 December 2026, friends in Ghana helped me test how quickly the API answers. One laptop in Ghana and one in London each sent 96 requests, one at a time, with a new connection for each. All 192 worked.

| Time to get the full answer | Ghana | London |
| --- | ---: | ---: |
| Median | 102 ms | 544 ms |
| 95% finished within | 267 ms | 664 ms |
| Slowest | 1,253 ms | 928 ms |

The typical answer took about a tenth of a second in Ghana and just over half a second in London. The London test gave a similar result when we repeated it the next day, with a median of 528 ms. Opening a secure connection explains a good part of that gap. It typically took 48 ms from Ghana and 261 ms from London, before the API had done any work.

The slowest request of all came from Ghana. It was a school search that took 1.25 seconds, but the API's logs show every school search around that time finishing in 25 ms or less. The delay happened somewhere outside the API, and we don't know where.

If you use the API, keep your connections open instead of making a new one each time.

## 50 requests at once

We also sent 1,000 requests from Ghana in short bursts, this time on connections that were already open.

| Requests at once | Answers per second | Median | 95% finished within |
| ---: | ---: | ---: | ---: |
| 1 | 21 | 37 ms | 130 ms |
| 5 | 71 | 65 ms | 156 ms |
| 10 | 85 | 103 ms | 248 ms |
| 25 | 82 | 263 ms | 518 ms |
| 50 | 88 | 539 ms | 907 ms |

All 1,000 worked. From 10 at once, the API stayed between 82 and 88 answers a second, and extra requests waited longer. These bursts lasted only a few seconds, so they don't show how it would cope with hours of heavy use. We also didn't record whether Dekka gave the API more resources during them.

## What we don't know yet

Two friends helped me test this, using two laptops. The Ghana test ran on a single day, and the search terms weren't exactly the same in both places. The results also don't compare Dekka with any other host.

Next I want to try it on a phone with mobile data in Ghana. How long does it take from typing "Prempeh" to picking the right school?

## Try it

PlacesGH is [open source](https://github.com/albertdugba/placesgh) and free to use. Start with the [docs](https://docs.placesgh.dev).
