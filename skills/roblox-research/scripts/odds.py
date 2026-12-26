#!/usr/bin/env python3
"""Exact-target waits under independent constant odds, optionally capped."""
import argparse
import json
import math


def positive_int(text):
    number = int(text)
    if not 1 <= number <= 10**12:
        raise argparse.ArgumentTypeError("Expected an integer in 1..1000000000000.")
    return number


def model(percent, attempts, minutes=None, guarantee=None):
    p = percent / 100.0
    if not 0 <= percent <= 100 or 0 < percent < 1e-10:
        raise ValueError("Use 0 or a percentage between 1e-10 and 100.")
    if minutes is not None and not 0 < minutes <= 1e9:
        raise ValueError("Minutes per attempt must be positive and at most 1e9.")
    if (type(attempts) is not int or attempts < 1 or
            (guarantee is not None and (type(guarantee) is not int or guarantee < 1))):
        raise ValueError("Attempt counts and guarantees must be positive integers.")
    log_miss = math.log1p(-p) if p < 1 else -math.inf

    def quantile(q):
        if p == 0:
            return None
        if p == 1:
            return 1
        threshold = math.log1p(-q) / log_miss
        # Correct floating point noise at integral boundaries.
        closest = round(threshold)
        if abs(closest - threshold) <= 4 * math.ulp(threshold):
            threshold = closest
        return max(1, math.ceil(threshold))

    def stats(cap=None):
        mean = 1 / p if p else None
        if cap:
            # Sum of survival probabilities up to the guaranteed attempt.
            mean = -math.expm1(cap * log_miss) / p if p else cap
        waits = {"mean": mean}
        for label, q in (("p50", .5), ("p90", .9), ("p95", .95)):
            n = quantile(q)
            waits[label] = min(n or cap, cap) if cap else n
        miss = 0 if cap and attempts >= cap else math.exp(attempts * log_miss)
        result = {"missPercentAfterAttempts": 100 * miss, "attemptsToFirst": waits}
        if minutes is not None:
            result["activeMinutesToFirst"] = {
                key: n * minutes if n is not None else None for key, n in waits.items()
            }
        return result

    data = {"percentPerAttempt": percent, "attempts": attempts,
            "minutesPerAttempt": minutes, "uncapped": stats()}
    if guarantee:
        data["guaranteedByAttempt"] = guarantee
        data["capped"] = stats(guarantee)
    if not p:
        data["note"] = "Uncapped target unreachable. Null waits mean never."
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--percent", required=True, type=float, help="1 means 1 percent.")
    parser.add_argument("--attempts", required=True, type=positive_int)
    parser.add_argument("--minutes", type=float, help="Active time per attempt.")
    parser.add_argument("--guarantee", type=positive_int, help="Exact target secured by this attempt.")
    args = parser.parse_args()
    try:
        print(json.dumps(model(**vars(args)), indent=2, allow_nan=False))
    except ValueError as err:
        parser.error(str(err))


if __name__ == "__main__":
    main()
