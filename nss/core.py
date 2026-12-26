"""NSS (IMSS social security number, 11 digits) validation with Luhn check digit."""


def compute_check_digit(first10: str) -> str:
    total = 0
    for i, c in enumerate(first10):
        d = int(c) * (1 if i % 2 == 0 else 2)
        total += d - 9 if d > 9 else d
    return str((10 - total % 10) % 10)


def validate_nss(value: str) -> dict:
    nss = "".join((value or "").split()).replace("-", "")
    if len(nss) != 11 or not nss.isdigit():
        return {"valid": False, "errors": ["debe tener 11 digitos"]}
    if compute_check_digit(nss[:10]) != nss[10]:
        return {"valid": False, "errors": ["digito verificador incorrecto"]}
    return {"valid": True, "errors": []}