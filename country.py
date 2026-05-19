class Country:
    """
    Representa un país con los datos extraídos del dict crudo de la API.

    Atributos:
        nombre (str)    : Nombre común del país.
        capital (str)   : Capital (primera de la lista si hay varias).
        region (str)    : Región geográfica.
        poblacion (int) : Población total.
        area (float)    : Superficie en km².
    """

    def __init__(self, data: dict):
        """
        Recibe el dict crudo que devuelve la API y extrae los atributos.

        Args:
            data (dict): Un elemento de la lista que retorna restcountries.com.
        """
        self.nombre    = data["name"]["common"]
        self.capital   = data.get("capital", ["—"])[0]
        self.region    = data.get("region", "—")
        self.poblacion = data.get("population", 0)
        self.area      = data.get("area", 0.0)

    def density(self) -> float:
        """
        Calcula la densidad poblacional.

        Returns:
            float: Habitantes por km². 0.0 si el área es desconocida.
        """
        return round(self.poblacion / self.area, 2) if self.area else 0.0

    def __str__(self) -> str:
        """Representación legible del país con todos sus datos."""
        return (
            f"{self.nombre} ({self.region})\n"
            f"  Capital   : {self.capital}\n"
            f"  Población : {self.poblacion:,}\n"
            f"  Área      : {self.area:,.2f} km²\n"
            f"  Densidad  : {self.density():,.2f} hab/km²"
        )

    def comparar(self, otros: list["Country"]) -> None:
        """
        Imprime una tabla comparativa entre este país y una lista de otros,
        e indica el ganador en población, área y densidad.

        Args:
            otros (list[Country]): Lista de países con los que comparar.
        """
        todos = [self] + otros

        # ── Tabla ─────────────────────────────────────────────────────────────
        sep = "─" * 64
        print(f"\n{'País':<20} {'Población':>14} {'Área (km²)':>12} {'Densidad':>16}")
        print(sep)
        for c in todos:
            densidad_str = f"{c.density():.2f} hab/km²"
            print(
                f"{c.nombre:<20} {c.poblacion:>14,} "
                f"{c.area:>12,.2f} {densidad_str:>16}"
            )
        print(sep)

        # ── Ganadores ─────────────────────────────────────────────────────────
        print(f"Mayor población : {max(todos, key=lambda c: c.poblacion).nombre}")
        print(f"Mayor área      : {max(todos, key=lambda c: c.area).nombre}")
        print(f"Mayor densidad  : {max(todos, key=lambda c: c.density()).nombre}")

    def __repr__(self) -> str:
        return f"Country(nombre='{self.nombre}', poblacion={self.poblacion})"