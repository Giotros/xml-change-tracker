# Examples

## Take snapshots, then compare two dates

```bash
pip install -r requirements.txt

# Day one
XML_URL=https://example.com/feed.xml python tracker.py

# Day two, same command again
XML_URL=https://example.com/feed.xml python tracker.py

# Compare
streamlit run streamlit_app.py
```

Pick the two dates in the dashboard. You get the totals for the period,
every product whose price or stock moved, and the five biggest stock
increases and decreases. That last list is usually the answer to the
question that started this tool: what changed since yesterday?

## Run it every morning

```cron
0 8 * * * cd /path/to/xml-change-tracker && XML_URL=https://example.com/feed.xml python tracker.py
```

Keep the real feed URL in your crontab or environment, not in the repo.
The `.env.example` file shows the shape with a placeholder.

## Compare two snapshots in your own script

`tools/history_diff.py` is a small standalone helper that diffs two
snapshots given as dicts of code to price and stock:

```python
from tools.history_diff import diff_snapshots

before = {"ABC-123": {"price": 14.90, "stock": 37}}
after = {"ABC-123": {"price": 13.50, "stock": 12}}
print(diff_snapshots(before, after))
```

It reports changed, added, and removed products with the price and stock
deltas, and it has no dependencies.
