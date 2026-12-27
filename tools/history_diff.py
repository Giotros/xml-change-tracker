"""Standalone diff for two feed snapshots.

Each snapshot is a dict mapping product code to a dict with "price" and
"stock". The result separates changed, added, and removed products so a
caller can show the movers without re-reading the whole history.
"""


def diff_snapshots(before, after):
    """Compare two snapshots and return changed, added, and removed codes."""
    changed = []
    for code in sorted(set(before) & set(after)):
        old, new = before[code], after[code]
        price_delta = round(new["price"] - old["price"], 2)
        stock_delta = new["stock"] - old["stock"]
        if price_delta or stock_delta:
            changed.append({
                "code": code,
                "price_delta": price_delta,
                "stock_delta": stock_delta,
            })
    return {
        "changed": changed,
        "added": sorted(set(after) - set(before)),
        "removed": sorted(set(before) - set(after)),
    }
