"""Export reviewed TOML entries as the static v1 package API."""

import argparse
from pathlib import Path

from validate import entries, git


def build(output, ref):
    packages = output / "v1" / "packages"
    packages.mkdir(parents=True)
    for name in entries(ref):
        body = git("show", f"{ref}:packages/{name}.toml")
        (packages / f"{name}.toml").write_bytes(body)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path)
    parser.add_argument("ref", nargs="?", default="HEAD")
    args = parser.parse_args()
    build(args.output, args.ref)
