"""Estimate average video bitrate for fitting an export under a file-size cap."""
import argparse
import json
from pathlib import Path

from decimal import Decimal, ROUND_FLOOR


def number(value):
    result = Decimal(str(value))
    if not result.is_finite():
        raise ValueError("number must be finite")
    return result


def run(data):
    seconds, cap, audio = (number(data[key]) for key in ("seconds", "cap_mb", "audio_kbps"))
    reserve = number(data.get("reserved_percent", 3))
    if seconds <= 0 or cap <= 0 or audio < 0 or not 0 <= reserve < 100:
        raise ValueError("check duration, cap, audio bitrate and reserve")
    total = cap * 8000 * (1 - reserve / 100) / seconds
    video = int((total - audio).to_integral_value(rounding=ROUND_FLOOR))
    if video <= 0:
        raise ValueError("cap cannot fit audio and a positive video bitrate")
    return {"video_target_kbps": video, "total_target_kbps": int(total),
            "cap_unit": "decimal MB"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="UTF-8 JSON input")
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        if not isinstance(payload, dict):
            raise ValueError("input must be a JSON object")
        result = run(payload)
        print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
    except (OSError, ValueError, KeyError, TypeError, ArithmeticError) as error:
        parser.exit(2, f"Invalid input: {error}\n")


if __name__ == "__main__":
    main()
