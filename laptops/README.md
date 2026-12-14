# Laptop CPU scores

[`32gb-cpu-scores.md`](32gb-cpu-scores.md) lists every 32 GB RAM laptop at
Australian Computer Traders with its PassMark CPU Mark.

To regenerate (needs network access to both sites):

```sh
mkdir -p pages && python3 scripts/scrape.py pages        # all laptop listing pages -> pages/all.json
curl -sSL -A "Mozilla/5.0 ... Chrome/130.0.0.0 Safari/537.36" -H 'Accept: text/html' \
  https://www.cpubenchmark.net/cpu-list/ -o cpu-list.html
python3 scripts/match.py cpu-list.html pages/all.json matched.json
python3 scripts/report.py matched.json "$(date +%F)" 32gb-cpu-scores.md
```

The store filters by RAM client-side via Findify, so `scrape.py` walks every
`?pgnum=N` page of the laptop category and `match.py` keeps titles with
"32GB RAM". Apple Silicon isn't on PassMark's CPU list page, so its scores are
hardcoded in `report.py` from the individual `cpu.php` pages.

## 8 GB+ dashboard data

[`dashboard/listings-8gb.json`](dashboard/listings-8gb.json) feeds the
"8 GB+ Computer CPU Value" dashboard: 1,452 in-stock laptops, desktops and mini
PCs with 8 GB of RAM or more from australiancomputertraders.com.au,
untech.com.au, ozlaptops.com.au, reboot-it.com.au and
computerandlaptopsales.com.au, each with its CPU's PassMark CPU Mark and
single-thread score. Refreshed 14 Dec 2026; Australian Computer Traders
rate-limited that run, so its rows are from 4 Dec (set `ACT_AS_OF` when running
`finalize.py` with carried-over ACT data, and each of its rows says so).

`dashboard/run.sh` rebuilds it:

- `scrape_cat.py`, `shopify.py` (`/products.json`) and `woo.py` (WooCommerce
  Store API) fetch the stores; `act_merge.py`, `shopcand.py`, `shopnorm.py` and
  `combine.py` keep in-stock items with 8 GB+ RAM (`ramparse.py`) and set type
  and grade.
- `cpu.py` reads the CPU from each title, falling back to the description;
  `overrides.py` fixes listings that name no model.
- `finalize.py` attaches scores from `pm/results.tsv` (read off each CPU's
  PassMark page), today's CPU Marks in `pt/list.html`, and the October data in
  `old/old.json`, then writes the JSON. CPUs with no score are printed as
  `NO SCORE` and left out, as are listings that name no specific CPU.
