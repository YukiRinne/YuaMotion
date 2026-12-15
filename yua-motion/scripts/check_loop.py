"""Screen a constant-frame-rate, one-period video for timing and visible seam outliers."""

import argparse
import json
import math
from fractions import Fraction
from pathlib import Path

import cv2
import numpy as np


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("video", type=Path)
    p.add_argument("--fps", type=Fraction, required=True)
    p.add_argument("--seconds", type=Fraction, required=True)
    p.add_argument("--roi", type=int, nargs=4, metavar=("X", "Y", "W", "H"))
    args = p.parse_args()
    if args.fps <= 0 or args.seconds <= 0:
        p.error("positive duration and FPS required")
    cap = cv2.VideoCapture(str(args.video.resolve()))
    if not cap.isOpened():
        p.error("cannot open video")
    fps = cap.get(cv2.CAP_PROP_FPS)
    count, steps = 0, []
    prev = None
    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                break
            height, width = frame.shape[:2]
            if args.roi:
                x, y, w, h = args.roi
                if min(x, y) < 0 or min(w, h) <= 0 or x + w > width or y + h > height:
                    p.error("ROI outside decoded picture")
                frame = frame[y : y + h, x : x + w]
            if prev is None:
                first = frame.copy()
            else:
                steps.append(float(cv2.absdiff(prev, frame).mean()))
            prev = frame
            count += 1
    finally:
        cap.release()
    if count < 3 or not math.isfinite(fps) or fps <= 0:
        p.error("need at least 3 decoded frames and a valid FPS")
    seam = float(cv2.absdiff(prev, first).mean())
    requested = args.fps * args.seconds
    expected = round(requested)
    match = count == expected and abs(fps - float(args.fps)) < 0.001
    print(
        json.dumps(
            {
                "file": args.video.name,
                "size": [width, height],
                "roi": args.roi,
                "fps": fps,
                "frames": count,
                "requested_frames": float(requested),
                "exact_frame_grid": requested.denominator == 1,
                "expected_frames": expected,
                "rounding_offset_seconds": float(expected / args.fps - args.seconds),
                "timing_matches": match,
                "decoded_seconds": count / fps,
                "exact_equal_neighbors": steps.count(0.0),
                "mean_abs_bgr_delta": {
                    "last_to_first": seam,
                    "first_to_second": steps[0],
                    "penultimate_to_last": steps[-1],
                    "median": float(np.median(steps)),
                    "p95": float(np.percentile(steps, 95)),
                    "max_internal": max(steps),
                },
                "seam_exceeds_all_internal_steps": seam > max(steps),
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    if not match:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
