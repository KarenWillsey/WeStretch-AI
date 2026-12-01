# Handover: CEO Data Studio Dashboard

Written 2026-11-23 for Claude Desktop (with Claude in Chrome). Picks up from a Claude Code chat with Karen.

## Who you are helping
Karen, CEO of WeStretch. Computer science degree from 35 years ago, not a developer for 30 years. She catches on fast but wants to **learn Data Studio as she goes**. She has a reading difficulty: use short, plain sentences, small steps, no dense text. Explain the idea behind each click in one line.

## The goal
Build **her own CEO view** of app data. She does not want to alter her programmer's report. Plan: **make a copy** of his report (File, Make a copy), name it "WeStretch - CEO View", and add her own page there.

- His report: `https://datastudio.google.com/u/0/reporting/856b2a4f-97f0-4502-bf11-040bbececc76/page/jR62F`
- Google renamed Looker Studio back to **Data Studio**. Same tool.
- She confirmed she can make the copy. **Not yet confirmed that she has made it.** Ask.

## What she wants first: the Apple table
One table for Apple. When it works, copy it for Google Play. A separate web table comes later (not specced).

**5 rows:** Yesterday, Rolling 7 days, 30 days, 60 days, Year to date.

**8 raw columns:** Impressions, Product page views, Downloads, Opens, Trials started, First purchases (trials converted to sales), Renewals (recurring sales after the first), Deletions.

**20 percentage columns** (each is a later step divided by an earlier step; Deletions is never used in a percentage):

| Divided by | Numerators |
|---|---|
| Impressions | Page views, Downloads, Opens, Trials, First purchases, Renewals (6) |
| Page views | Downloads, Opens, Trials, First purchases, Renewals (5) |
| Downloads | Opens, Trials, First purchases, Renewals (4) |
| Opens | Trials, First purchases, Renewals (3) |
| Trials | First purchases, Renewals (2) |

**Arrows:** every number shows an arrow for whether it went up or down against the previous period of the same length (7 days vs the 7 days before). **Green up, red down. Deletions are reversed: down is green.** She confirmed the deletions rule. The comparison basis (previous period of same length) is my assumption; she did not object but never explicitly confirmed it.

Note to tell her once: the percentages are period against period (trials this week / impressions this week), not the same group of people followed over time.

## Proposed build
- **5 stacked tables, one per row**, each with its own date range and comparison turned on. Data Studio then draws the green/red arrows natively. Invert the colours for Deletions.
- The 20 percentages are **calculated fields**, e.g. `SUM(Downloads) / SUM(Impressions)`. Let Karen write the first one herself, then supply the rest.
- Google table = copy of the Apple table, pointed at Google's numbers.

## What we found
His report's data sources (Resource, Manage added data sources): **WeStretch - Website** (Google Analytics), **Search console westretch.ca** (Search Console), **WeStretch App** (Google Analytics). No database, nothing from Apple or Google Play. Apple impressions and page views do not exist in Google Analytics, so his report cannot supply her numbers.

Her programmer says the Apple data lives in a **MySQL** database that has been set up for Data Studio:
- Host: `35.203.109.227` (leave port blank, default 3306)
- Database: `AnalyticsTest`
- Username: `datastudio@westretch.ca` (the password is in the note from her programmer; it is deliberately not in this file)
- Programmer's note: use **Campaign_Tbl** to get the Apple statistics and Play Store API statistics, then join to **CM__Map_Tbl** and **Entry_Tbl**.
- Tables and column names are **unknown**. We have not seen them.

## Where we are stuck
Adding the MySQL data source fails with **"Data Set Configuration Error: Can't connect to the database" (Error ID 5df47415)**.

I gave Karen this checklist. **She has not told us which items she tried or the result:**
1. Retype the password and host by hand (the password has `&`, `$`, `>`; a stray space from pasting breaks it).
2. Try the username as `datastudio` without `@westretch.ca`, and with it.
3. Toggle Enable SSL on, then off.
4. If all fail, it is the database firewall. Programmer must allow Data Studio's MySQL connector IP addresses (Google publishes the list in the connector help page), confirm the exact username, and say whether SSL is required.

## Safe connection plan (researched 2026-11-24)
Host `35.203.109.227` is a Google Cloud address. Ask the programmer if it is **Cloud SQL**.
- **If Cloud SQL (best):** use Data Studio's **Google Cloud SQL for MySQL** connector, not the plain MySQL one. Programmer gives Karen's Google account the `Cloud SQL Client` role and sends the instance connection name (`project:region:instance`). No firewall opening needed. If the DB has only a private IP, he turns on "Private path for Google Cloud services".
- **If not Cloud SQL (fallback):** allow only Google's Data Studio range `142.251.74.0/23` on port 3306, require SSL, and use a read-only user limited to the 3 tables. Never open 0.0.0.0/0.
- **Safest of all (later, if wanted):** copy the data into BigQuery and point Data Studio at BigQuery.

## Next steps
1. Ask Karen what happened with the checklist. If steps 1 to 3 failed, help her send the programmer the firewall message in step 4.
2. Once connected, choose **Custom Query** and write the join across Campaign_Tbl, CM__Map_Tbl and Entry_Tbl. Needs column names: get them from the connector's table list, or ask the programmer for `DESCRIBE <table>;` on each. Karen has a CS degree, so show her the SQL and explain it.
3. Check the 8 raw numbers exist as daily rows. Trials, renewals and deletions are the likely gaps. If missing, the programmer must add them (offer to write a column spec).
4. Add the data source to the copy only, build the five tables, calculated fields, conditional colours.
5. Mirror to Google Play. Web table later.

## Rules
- Never edit the programmer's original report. Work only in the copy.
- Do not paste the database password into any file in this repo or any document.
- Do not invent column names or numbers. Read them from the data source.
- Karen may speak her wishes aloud; she holds back more detail until she knows what is possible. Keep her in charge of the design.
