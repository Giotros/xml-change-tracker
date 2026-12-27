<p align="center">
  <img src="assets/banner.svg" alt="xml-change-tracker. What changed since yesterday?" width="100%"/>
</p>

A small tool that watches an XML product feed and keeps a history of
prices and stock, so I can see what changed between two dates without
opening the feed by hand.

I built it for a specific job: an e-commerce feed where wholesale
prices and per-warehouse availability change during the day, and the
question that kept coming back was "what changed since yesterday?".
The feed alone only shows the current picture, so I needed something
that takes snapshots and compares them.

## How it works

Two pieces, no database:

- **`tracker.py`**: downloads the XML feed, reads the `<product>`
  nodes, keeps the code, wholesale price and total stock across
  warehouses, and appends one row per product to `data/history.csv`
  with a timestamp. It runs once and exits. Scheduling is left to
  cron, or whatever else runs on a timer.
- **`streamlit_app.py`**: a dashboard over `history.csv`. Pick two
  dates and it shows total products, total stock and average price
  for the period, the products that changed in price or stock, and
  the 5 biggest stock increases and decreases.

One detail worth knowing before you read the numbers: the feed I was
watching did not give exact quantities per warehouse, only a status
(green or orange) and the quantity thresholds behind each status. So
"stock" here is an estimate from those thresholds, not an exact unit
count. Good enough for spotting change. I would not trust it for
inventory management.

## Architecture

<p align="center">
  <img src="assets/architecture.svg" alt="How xml-change-tracker fits together: XML feed, tracker snapshot, history CSV, dashboard, changes." width="100%"/>
</p>

## Running it

Needs Python 3.10 or newer.

```bash
pip install -r requirements.txt

# 1. Take a snapshot of the feed
XML_URL=https://example.com/feed.xml python tracker.py

# 2. Open the dashboard
streamlit run streamlit_app.py
```

The feed URL comes from the `XML_URL` environment variable (see
`.env.example`) and never goes in the code. The dashboard needs at
least two snapshots on different dates for the comparison to mean
anything. With a single snapshot it will ask you to pick other dates.

To collect history on its own, put `tracker.py` on cron, every
morning for example:

```cron
0 8 * * * cd /path/to/xml-change-tracker && XML_URL=https://example.com/feed.xml python tracker.py
```

### With Docker

The `Dockerfile` runs the Streamlit dashboard:

```bash
docker build -t xml-change-tracker .
docker run -p 8501:8501 -v "$PWD/data:/app/data" xml-change-tracker
```

The volume is there so the container can see the `data/history.csv`
that `tracker.py` writes on the host. Tracking itself does not run
inside the container. It runs separately, as above.

## Adapting it to another feed

The field names in `calculate_stock_and_price()` (wholesale price,
warehouse statuses, quantity thresholds) belong to the feed this tool
was written for. For a different feed you change the mapping there.
The rest of the flow, snapshot to CSV and date comparison, stays the
same. The XML is expected to have repeating `<product>` nodes with a
`code` field per product.

## Stack

- Python, [pandas](https://pandas.pydata.org/) for XML parsing and
  comparisons
- [Streamlit](https://streamlit.io/) for the dashboard
- `requests` for downloading the feed, CSV for storage
- Docker for the dashboard

## Examples and security

A worked example with sample snapshots is in
[docs/EXAMPLES.md](docs/EXAMPLES.md). To report a security problem, see
[SECURITY.md](SECURITY.md).

## Things I still want to do

- Move the field mapping into a config file, instead of editing code
  for every feed.
- Get notified when a price changes on a product I watch, instead of
  opening the dashboard to check.
- Avoid writing a duplicate snapshot when the tracker runs twice in
  one day with no changes.
- A few tests around the parsing, because XML feeds change shape
  without asking anyone.

## License

MIT. See [LICENSE](LICENSE).
