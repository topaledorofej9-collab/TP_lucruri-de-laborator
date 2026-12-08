import argparse
import hashlib
import os

# Semnaturi fixe (magic bytes) pentru tipurile de fisiere suportate
MAGIC = {
    b"\x89PNG": "PNG",
    b"%PDF": "PDF",
    b"PK\x03\x04": "ZIP",
}


def tip(head):
    """Determina tipul fisierului pe baza primilor octeti (magic bytes)."""
    for semnatura, nume in MAGIC.items():
        if head.startswith(semnatura):
            return nume
    # Dupa verificarea tuturor semnaturilor, tipul ramane necunoscut
    return "necunoscut"


def amprenta_fisier(cale):
    """Citeste fisierul in mod binar cu with si intoarce tipul si amprenta SHA-256."""
    with open(cale, "rb") as f:
        date = f.read()
    return {
        "nume": os.path.basename(cale),
        "tip": tip(date[:8]),
        "sha256": hashlib.sha256(date).hexdigest()[:16],
    }


def scaneaza(folder):
    """Scaneaza toate fisierele dintr-un folder si intoarce lista cu fisele lor."""
    rez = []
    for nume in sorted(os.listdir(folder)):
        cale = os.path.join(folder, nume)
        if os.path.isfile(cale):
            rez.append(amprenta_fisier(cale))
    return rez


def amprente_lenes(folder):
    """Generator care produce fisele fisierelor pe rand, cu consum redus de memorie."""
    for nume in sorted(os.listdir(folder)):
        cale = os.path.join(folder, nume)
        if os.path.isfile(cale):
            yield amprenta_fisier(cale)


def main():
    """Punctul de intrare CLI: primeste folderul si afiseaza tabelul de amprente."""
    parser = argparse.ArgumentParser(
        description="Unealta de forensics pentru identificarea tipului si amprentei SHA-256."
    )
    parser.add_argument("folder", help="Calea catre folderul cu fisiere de scanat")
    args = parser.parse_args()

    for fisa in scaneaza(args.folder):
        nume = fisa["nume"]
        tip_fisier = fisa["tip"]
        sha256 = fisa["sha256"]
        print(f"{nume:14} {tip_fisier:11} {sha256}")


if __name__ == "__main__":
    main()
