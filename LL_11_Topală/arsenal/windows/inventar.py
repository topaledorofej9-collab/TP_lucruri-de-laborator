from dataclasses import dataclass, asdict
import json
import argparse

# ---------------------------------------------------------------------------
# Constante
# ---------------------------------------------------------------------------

CAI_SUSPECTE = ("\\Temp\\", "\\Roaming\\")
SUSPECTE_ID = {4625, 1102, 7045}


# ---------------------------------------------------------------------------
# Lucrarea A — Clasele de date
# ---------------------------------------------------------------------------

@dataclass
class Proces:
    pid: int
    nume: str
    user: str
    cale: str

    def e_suspect(self) -> bool:
        """Returneaza True daca procesul ruleaza dintr-un folder suspect."""
        return any(cale in self.cale for cale in CAI_SUSPECTE)


@dataclass
class Eveniment:
    id: int
    nivel: str
    sursa: str
    cont: str
    mesaj: str

    def e_suspect(self) -> bool:
        """Returneaza True daca ID-ul e suspect SAU nivelul e 'critical'."""
        return self.id in SUSPECTE_ID or self.nivel == "critical"


# ---------------------------------------------------------------------------
# Functii de incarcare din JSON
# ---------------------------------------------------------------------------

def procese_din_json(cale: str) -> list[Proces]:
    """Citeste un fisier JSON si returneaza o lista de obiecte Proces."""
    with open(cale, encoding="utf-8") as f:
        return [Proces(**d) for d in json.load(f)]


def evenimente_din_json(cale: str) -> list[Eveniment]:
    """Citeste un fisier JSON si returneaza o lista de obiecte Eveniment."""
    with open(cale, encoding="utf-8") as f:
        return [Eveniment(**d) for d in json.load(f)]


# ---------------------------------------------------------------------------
# Lucrarea B — Clasa Inventar
# ---------------------------------------------------------------------------

@dataclass
class Inventar:
    procese: list

    @classmethod
    def din_json(cls, cale: str) -> "Inventar":
        """Constructor alternativ: umple inventarul din fisierul JSON."""
        with open(cale, encoding="utf-8") as f:
            return cls([Proces(**d) for d in json.load(f)])

    def __len__(self) -> int:
        return len(self.procese)

    def suspecte(self) -> list[Proces]:
        """Lista proceselor care se declara suspecte."""
        return [p for p in self.procese if p.e_suspect()]

    def pe_user(self) -> dict:
        """Dictioanr user -> lista de nume de procese."""
        rezultat: dict = {}
        for p in self.procese:
            rezultat.setdefault(p.user, []).append(p.nume)
        return rezultat


# ---------------------------------------------------------------------------
# Raport principal (B3)
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description="Inventar procese si jurnal de evenimente Windows"
    )
    parser.add_argument("capturi", help="Calea catre folderul cu fisierele JSON")
    parser.add_argument(
        "--json", action="store_true", help="Afiseaza raportul in format JSON"
    )
    args = parser.parse_args()

    inv = Inventar.din_json(args.capturi + "/procese.json")
    ev = evenimente_din_json(args.capturi + "/evenimente.json")
    alarma = [e for e in ev if e.e_suspect()]

    if args.json:
        raport = {
            "procese_suspecte": [asdict(p) for p in inv.suspecte()],
            "evenimente_alarma": [asdict(e) for e in alarma],
        }
        print(json.dumps(raport, indent=2, ensure_ascii=False))
    else:
        # Raport text citibil
        suspecte = inv.suspecte()
        print(f"Procese: {len(inv)} | suspecte: {len(suspecte)}")
        for p in suspecte:
            print(f"  [{p.pid}] {p.nume}  ({p.user})  {p.cale}")

        print(f"Evenimente: {len(ev)} | alarma: {len(alarma)}")
        for e in alarma:
            print(f"  {e.id} [{e.nivel}] {e.cont}: {e.mesaj}")


if __name__ == "__main__":
    main()
