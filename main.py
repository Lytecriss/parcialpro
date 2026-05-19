from country_api import CountryAPI
from country import Country


# ---------------------------------------------------------------------------
# Mapa letra → país  (CRISTHIAN + ESMEYDA, sin repetición)
# ---------------------------------------------------------------------------
LETTER_COUNTRY_MAP: dict[str, str] = {
    "C": "Canada",
    "R": "Russia",
    "I": "India",
    "S": "Spain",
    "T": "Thailand",
    "H": "Hungary",
    "A": "Argentina",
    "N": "Norway",
    "E": "Egypt",
    "M": "Mexico",
    "Y": "Yemen",
    "D": "Denmark",
}

NAMES = ["CRISTHIAN", "ESMEYDA"]


# ---------------------------------------------------------------------------
# Sección 1 — Países de CRISTHIAN + ESMEYDA
# ---------------------------------------------------------------------------

def build_names_countries() -> list[str]:
    """Lista única de países según el mapa de letras."""
    seen: set[str]     = set()
    ordered: list[str] = []
    for name in NAMES:
        for letter in name.upper():
            country = LETTER_COUNTRY_MAP.get(letter)
            if country and country not in seen:
                seen.add(country)
                ordered.append(country)
    return ordered


def print_ranking(titulo: str, countries: list[Country], key) -> None:
    """Imprime un ranking de países ordenados por el criterio dado."""
    sep = "─" * 52
    print(f"\n  📊 {titulo}")
    print(f"  {sep}")
    print(f"  {'#':<4} {'País':<20} {'Valor':>24}")
    print(f"  {sep}")
    for i, c in enumerate(sorted(countries, key=key, reverse=True), 1):
        print(f"  {i:<4} {c.nombre:<20} {key(c):>24,.2f}")
    print(f"  {sep}")


def section_names(api: CountryAPI) -> None:
    print("\n" + "═" * 62)
    print("  SECCIÓN 1 — Países de CRISTHIAN + ESMEYDA")
    print("═" * 62)

    letras = list(dict.fromkeys(l for n in NAMES for l in n.upper()))
    print("\n  Asignación letra → país:")
    for l in letras:
        print(f"    {l} → {LETTER_COUNTRY_MAP.get(l, '—')}")

    nombres = build_names_countries()
    print(f"\n  Consultando {len(nombres)} países concurrentemente...\n")
    countries = api.by_names_concurrente(nombres)

    if not countries:
        print("  No se obtuvieron países.")
        return

    print_ranking("Por POBLACIÓN",  countries, lambda c: c.poblacion)
    print_ranking("Por ÁREA (km²)", countries, lambda c: c.area)
    print_ranking("Por DENSIDAD",   countries, lambda c: c.density())

    # Top 3 al final de la sección
    print_top3(countries)


# ---------------------------------------------------------------------------
# Top 3 por cada criterio
# ---------------------------------------------------------------------------

def print_top3(countries: list[Country]) -> None:
    """Muestra los 3 primeros países por población, área y densidad."""
    sep = "─" * 52
    print(f"\n  🏆 TOP 3 POR CRITERIO")
    print(f"  {sep}")

    for titulo, key in [
        ("Población",  lambda c: c.poblacion),
        ("Área (km²)", lambda c: c.area),
        ("Densidad",   lambda c: c.density()),
    ]:
        top = sorted(countries, key=key, reverse=True)[:3]
        print(f"\n  🔹 {titulo}:")
        for i, c in enumerate(top, 1):
            print(f"    {i}. {c.nombre:<20} {key(c):>20,.2f}")

    print(f"  {sep}")

def main() -> None:
    api = CountryAPI()
    section_names(api)

    print("\n" + "═" * 62)
    print("  ✅  Programa finalizado.")
    print("═" * 62 + "\n")


if __name__ == "__main__":
    main()