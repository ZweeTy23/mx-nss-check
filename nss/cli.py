import argparse
import sys

from .core import validate_nss


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="nss", description="Valida NSS del IMSS.")
    p.add_argument("values", nargs="+")
    a = p.parse_args(argv)
    ok = True
    for v in a.values:
        r = validate_nss(v)
        ok &= r["valid"]
        print(f"{v}: {'OK' if r['valid'] else 'INVALIDO - ' + ', '.join(r['errors'])}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())