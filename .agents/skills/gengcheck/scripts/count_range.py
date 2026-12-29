"""Find possible integer successes behind a rounded proportion or percentage."""
import argparse
import json
import re
from fractions import Fraction
from math import ceil, floor


def count_range(n, reported):
    if n <= 0:
        raise ValueError('denominator must be positive')
    if not re.fullmatch(r'[0-9]+(?:\.[0-9]+)?%?', reported):
        raise ValueError('use a decimal such as 0.800 or 80.0%')
    text = reported.rstrip('%')
    scale = 100 if reported.endswith('%') else 1
    digits = len(text.partition('.')[2])
    center = Fraction(text) * n / scale
    if center > n:
        raise ValueError('rate must be between 0 and 1 or 0% and 100%')
    # Include both ties so that an unknown rounding policy cannot cause a false hit.
    radius = Fraction(n, 2 * scale * 10**digits)
    low, high = center - radius, center + radius
    first, last = max(0, ceil(low)), min(n, floor(high))
    if first > last:
        status = 'incompatible'
    elif first == last and first in (low, high):
        status = 'tie_only'
    else:
        status = 'possible'
    return dict(n=n, reported=reported, status=status,
                inclusive_count_range=[first, last] if first <= last else None)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('n', type=int)
    parser.add_argument('reported', nargs='+')
    args = parser.parse_args()
    try:
        print(json.dumps([count_range(args.n, x) for x in args.reported], indent=2))
    except ValueError as error:
        parser.error(str(error))
