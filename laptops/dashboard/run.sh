#!/bin/sh
# Rebuild listings-8gb.json from live store data. Run from this directory.
# Needs network access to the five stores; pt/list.html is PassMark's CPU list
# (https://www.cpubenchmark.net/cpu-list/), saved by hand because PassMark blocks plain curl.
set -e
S=$(pwd)
mkdir -p pages shop cls
python3 ../scripts/scrape.py pages
for c in laptop-computers desktop-computers all-in-one apple-desktops-all-in-ones; do
  mkdir -p act/$c && python3 bin/scrape_cat.py act/$c /$c/ $c.json
done
for h in www.untech.com.au www.ozlaptops.com.au reboot-it.com.au; do python3 bin/shopify.py $h shop/$h.json; done
python3 bin/woo.py cls/woo.json
python3 bin/act_merge.py "$S"
python3 bin/shopcand.py "$S"
python3 bin/shopnorm.py "$S"
python3 bin/combine.py "$S"
python3 bin/cpu.py "$S"
python3 bin/finalize.py "$S"   # prints NO SCORE for CPUs missing from pm/results.tsv
