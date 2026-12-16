from datetime import date

CHEIE_CONTROL = (2, 7, 9, 1, 4, 6, 3, 5, 8, 2, 7, 9)
CODURI_JUDET_VALIDE = set(range(1, 49)) | {51, 52, 70}

MAPARE_PRIMA_CIFRA = {
    1: ("Masculin", 1900),
    2: ("Feminin", 1900),
    3: ("Masculin", 1800),
    4: ("Feminin", 1800),
    5: ("Masculin", 2000),
    6: ("Feminin", 2000),
    7: ("Masculin", None),
    8: ("Feminin", None),
}

LUNI_RO = (
    "",
    "ianuarie",
    "februarie",
    "martie",
    "aprilie",
    "mai",
    "iunie",
    "iulie",
    "august",
    "septembrie",
    "octombrie",
    "noiembrie",
    "decembrie",
)


def analizeaza_cnp(cnp: str) -> tuple[str, date]:
    """Valideaza un CNP romanesc si returneaza (sex, data_nasterii)."""
    cnp = cnp.strip()

    if not cnp:
        raise ValueError("CNP-ul nu poate fi gol.")

    if not (cnp.isascii() and cnp.isdigit()):
        if any(ch.isalpha() for ch in cnp):
            raise ValueError("CNP-ul nu este corect: contine litere.")
        raise ValueError("CNP-ul nu este corect: trebuie sa contina doar cifre.")

    if len(cnp) != 13:
        raise ValueError(
            f"CNP-ul nu este corect: trebuie sa aiba exact 13 cifre (are {len(cnp)})."
        )

    prima_cifra = int(cnp[0])
    if prima_cifra not in MAPARE_PRIMA_CIFRA:
        raise ValueError(
            "CNP-ul nu este corect: prima cifra trebuie sa fie intre 1 si 8."
        )

    sex, secol = MAPARE_PRIMA_CIFRA[prima_cifra]
    aa = int(cnp[1:3])
    ll = int(cnp[3:5])
    zz = int(cnp[5:7])

    if secol is None:
        an_curent = date.today().year
        an = 2000 + aa if 2000 + aa <= an_curent else 1900 + aa
    else:
        an = secol + aa

    try:
        data_nasterii = date(an, ll, zz)
    except ValueError as exc:
        raise ValueError("CNP-ul nu este corect: data nasterii este invalida.") from exc

    cod_judet = int(cnp[7:9])
    if cod_judet not in CODURI_JUDET_VALIDE:
        raise ValueError("CNP-ul nu este corect: codul de judet este invalid.")

    if cnp[9:12] == "000":
        raise ValueError(
            "CNP-ul nu este corect: numarul de ordine nu poate fi 000."
        )

    suma = sum(int(cnp[i]) * CHEIE_CONTROL[i] for i in range(12))
    rest = suma % 11
    cifra_asteptata = 1 if rest == 10 else rest
    if int(cnp[12]) != cifra_asteptata:
        raise ValueError("CNP-ul nu este corect: cifra de control este incorecta.")

    return sex, data_nasterii


def formateaza_data(data: date) -> str:
    """Formateaza data nasterii in format romanesc."""
    return f"{data:%d.%m.%Y} ({data.day} {LUNI_RO[data.month]} {data.year})"


def main() -> None:
    try:
        cnp_introdus = input("Introduceti CNP-ul: ")
    except (EOFError, KeyboardInterrupt):
        print("\nOperatie anulata.")
        return

    try:
        sex, data_nasterii = analizeaza_cnp(cnp_introdus)
    except ValueError as err:
        print(f"Eroare: {err}")
        return

    print(f"Sex: {sex}")
    print(f"Data nasterii: {formateaza_data(data_nasterii)}")


if __name__ == "__main__":
    main()
