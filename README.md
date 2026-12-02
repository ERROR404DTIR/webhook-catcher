# Webhook Catcher

<p align="center"><img src="assets/banner.svg" alt="Webhook Catcher animated banner" width="100%"></p>

**A loopback-first HTTP webhook inbox that records request metadata to a JSONL file for local debugging.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white) ![Dependencies](https://img.shields.io/badge/Dependencies-Standard%20Library-16A34A) ![License](https://img.shields.io/badge/License-MIT-8B5CF6)

## Why it exists

Testing webhook senders normally requires a public endpoint. Webhook Catcher provides a local receiver for development and keeps the captured requests on disk.

## Features

- Binds to 127.0.0.1 by default; network exposure requires an explicit host option.
- Records method, path, timestamp, selected headers and a bounded request body.
- Redacts Authorization, Cookie and API-key headers before writing.
- Provides a lightweight /health endpoint and JSONL output.

## Requirements and run

Python 3.10 or newer. No package installation or API key is required.

```bash
python3 main.py --port 8765 --out inbox.jsonl
```

## Example

```bash\ncurl -X POST http://127.0.0.1:8765/hooks/demo -H 'Content-Type: application/json' -d '{\"event\":\"build.finished\"}'\n```

## Project layout

- `main.py` — application and command-line interface
- `tests/test_main.py` — unit tests
- `assets/banner.svg` — animated README artwork
- `.github/workflows/tests.yml` — automated test workflow

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## Notes

Captured request bodies may contain private data. Keep the listener on loopback, use test payloads and review the output file before sharing it. The server does not forward requests.

## Contributing

Please include a small, non-sensitive test fixture for parser or calculation changes.

## License

MIT. See [LICENSE](LICENSE).
