# ADS-B Aircraft Tracker (Offline Demo)

Reads decoded ADS-B-like JSON records and summarizes the most recent position per ICAO address. The supplied data is synthetic.

## Run

```sh
python tracker.py sample.jsonl
python -m unittest -v
```

## Architecture

Input → validation / processing → output

## Files

- `tracker.py`
- `sample.jsonl`
- `test_tracker.py`

## Scope and limitations

No RF reception or Mode S decoding. Not for operational aviation use. No live aircraft data.

## Status

Independent learning portfolio prototype. See test instructions above. No employer material or claimed hardware validation.

[Engineering validation report](https://github.com/sam08git/sam08git/blob/main/VALIDATION.md)
