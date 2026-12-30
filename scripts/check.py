"""Estimate capacity for one homogeneous resource pool under a node loss. Use a common unit. Repeat for memory, CPU and storage separately."""
import argparse
import json
import math
from pathlib import Path

EXAMPLE = json.loads(r'''{"nodes":3,"lost":1,"usable_per_node":4,"target_utilization":0.75,"peak":7}''')
EXPECTED = json.loads(r'''{"capacity":6.0,"shortfall":1.0}''')


def require(ok):
    if not ok:
        raise ValueError("Invalid or inconsistent input")


def label(value):
    require(type(value) is str and value.strip() and value.isprintable())
    return value


def ids(items):
    require(type(items) is list and all(label(x) for x in items))
    require(len(items) == len(set(items)))
    return items


def number(x):
    require(type(x) in (int, float) and math.isfinite(x) and x >= 0)
    return x


def positive(x):
    require(number(x) > 0)
    return x


def count(x):
    require(type(x) is int and x >= 0)
    return x


def evaluate(d):
    nodes,lost = count(d["nodes"]),count(d["lost"])
    require(nodes > 0 and lost <= nodes and positive(d["target_utilization"]) <= 1)
    available = (nodes-lost)*positive(d["usable_per_node"])*d["target_utilization"]
    return {"capacity":available,"shortfall":max(0,number(d["peak"])-available)}


def decode(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs))
    return obj


def invalid(_):
    raise ValueError("Use finite numbers")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path)
    group.add_argument("--example", action="store_true")
    group.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        if args.example:
            output = EXAMPLE
        elif args.self_test:
            require(evaluate(EXAMPLE) == EXPECTED)
            for bad in ({}, None, []):
                try:
                    evaluate(bad)
                except (TypeError, KeyError, ValueError):
                    continue
                raise ValueError("Unexpected acceptance")
            output = {"self_test":"pass"}
        else:
            path = args.input
            require(path.is_file() and not path.is_symlink())
            with path.open("rb") as f:
                raw = f.read(2_000_001)
            require(len(raw) <= 2_000_000)
            data = json.loads(raw.decode("utf-8-sig"), object_pairs_hook=decode, parse_constant=invalid)
            require(type(data) is dict)
            output = evaluate(data)
        print(json.dumps(output, ensure_ascii=False, indent=2, allow_nan=False))
    except (ValueError, KeyError, TypeError, AttributeError, OSError, OverflowError, RecursionError):
        parser.error("Invalid input. Compare your local JSON with --example and check IDs and units.")


if __name__ == "__main__":
    main()
