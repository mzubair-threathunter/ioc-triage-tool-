## How it works

1. Reads each indicator (IP address or domain) from the CSV file.
2. Checks it against the local blocklist.
3. Prints a match or no-match result for each indicator, then a summary count.

## Sample output

```
203.0.113.45           ip       match
198.51.100.10          ip       no match
bad-example.test       domain   match

Summary: {'match': 2, 'no match': 1}
```

## Next steps
- Replace the local blocklist with a threat intelligence feed
- Add export to CSV or JSON for SIEM ingestion
