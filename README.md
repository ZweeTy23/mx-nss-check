# mx-nss-check

Valida el Numero de Seguridad Social (NSS) del IMSS: 11 digitos y digito verificador (Luhn). Sin dependencias.

```bash
python -m nss 12345678903
```

## Limites

Solo revisa formato y digito. No confirma que el NSS exista en el IMSS.

## Pruebas

```bash
python -m unittest discover -s tests
```

MIT.
