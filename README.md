# Delivery Size Budget

Estimate average video bitrate for fitting an export under a file-size cap.

## Run locally

Requires Python 3.10 or newer. No external packages or accounts are required.

```sh
python3 scripts/run.py example.json
python3 check.py
```

The command prints JSON to standard output. Use `example.json` as an input template and compare
its results with `expected.json`. Invalid input exits with code 2.

## Input and interpretation

Supply duration in seconds, cap in decimal MB, audio bitrate in decimal kbps, and an optional reserved_percent (3 by default). Use the video target as an average bitrate estimate and verify the rendered file size. Encoder behavior, container overhead, and extra tracks can change the result.

## Example result

Run `python3 scripts/run.py example.json` from the repository root. The included sample produces this output.

```json
{
  "video_target_kbps": 3105,
  "total_target_kbps": 3233,
  "cap_unit": "decimal MB"
}
```

[Report a problem or propose a change](CONTRIBUTING.md)
