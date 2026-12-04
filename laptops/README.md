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
