from concurrent.futures import ThreadPoolExecutor, as_completed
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
# Consulta concurrente
# ---------------------------------------------------------------------------

def fetch_concurrently(api: CountryAPI, names: list[str]) -> list[Country]:
    """Consulta múltiples países en paralelo con ThreadPoolExecutor."""
    results: list[Country] = []
    errors:  list[str]     = []

    with ThreadPoolExecutor(max_workers=min(8, len(names))) as executor:
        future_to_name = {executor.submit(api.by_name, n): n for n in names}
        for future in as_completed(future_to_name):
            name = future_to_name[future]
            try:
                results.append(future.result())
                print(f"  ✔  {name} consultado.")
            except Exception as exc:
                errors.append(name)
                print(f"  ✘  '{name}' falló: {exc}")

    if errors:
        print(f"\n  No obtenidos: {', '.join(errors)}")
    return results


# ---------------------------------------------------------------------------
# Sección 1 — Países de CRISTHIAN + ESMEYDA (ordenados 3 formas)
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

    # Mostrar asignación letra → país
    letras = list(dict.fromkeys(l for n in NAMES for l in n.upper()))
    print("\n  Asignación letra → país:")
    for l in letras:
        print(f"    {l} → {LETTER_COUNTRY_MAP.get(l, '—')}")

    nombres = build_names_countries()
    print(f"\n  Consultando {len(nombres)} países concurrentemente...\n")
    countries = fetch_concurrently(api, nombres)

    if not countries:
        print("  No se obtuvieron países.")
        return

    print_ranking("Por POBLACIÓN",  countries, lambda c: c.poblacion)
    print_ranking("Por ÁREA (km²)", countries, lambda c: c.area)
    print_ranking("Por DENSIDAD",   countries, lambda c: c.density())


# ---------------------------------------------------------------------------
# Sección 2 — Comparación exacta del ejemplo del profe
# ---------------------------------------------------------------------------

def section_comparison(api: CountryAPI) -> None:
    print("\n" + "═" * 62)
    print("  SECCIÓN 2 — Comparación: Spain, Denmark, Uzbekistan")
    print("═" * 62 + "\n")

    # Así lo muestra el profe en la diapositiva 26:
    espana = api.by_name("spain")
    din    = api.by_name("denmark")
    uzb    = api.by_name("uzbekistan")

    espana.comparar([din, uzb])


# ---------------------------------------------------------------------------
# Punto de entrada
# ---------------------------------------------------------------------------

def main() -> None:
    print("\n" + "═" * 62)
    print("Programación Avanzada")
    print("═" * 62)

    api = CountryAPI()
    section_names(api)
    section_comparison(api)

    print("\n" + "═" * 62)
    print("  ✅  Programa finalizado.")
    print("═" * 62 + "\n")


if __name__ == "__main__":
    main()