import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from requests.exceptions import HTTPError, ConnectionError, Timeout
import requests
from country import Country


BASE_URL = "https://restcountries.com/v3.1"


class CountryAPI:
    """Cliente para consumir la API pública de RestCountries."""

    def __init__(self, base_url: str = BASE_URL):
        self.base_url = base_url

    def _get(self, url: str) -> list[dict]:
        """
        Ejecuta el GET y maneja todos los errores.

        Args:
            url (str): URL completa a consultar.

        Returns:
            list[dict]: Lista de dicts crudos de la API.

        Raises:
            ValueError: Si hay error de red o respuesta inválida.
        """
        try:
            r = requests.get(url, timeout=5)
            r.raise_for_status()
            return r.json()
        except Timeout:
            raise ValueError("⏱ La API tardó demasiado. Intentá de nuevo.")
        except ConnectionError:
            raise ValueError("📡 Sin conexión a internet.")
        except HTTPError as e:
            raise ValueError(
                f"❌ Error {e.response.status_code}: recurso no encontrado."
            ) from e

    def by_name(self, name: str) -> Country:
        """
        Busca un país por nombre y retorna un objeto Country.

        Args:
            name (str): Nombre del país en inglés.

        Returns:
            Country: Objeto con los datos del país.
        """
        url  = f"{self.base_url}/name/{name}"
        data = self._get(url)
        return Country(data[0])

    def by_names_concurrente(self, nombres: list) -> list[Country]:
        """
        Consulta múltiples países en paralelo usando ThreadPoolExecutor.

        Args:
            nombres (list): Lista de nombres de países a consultar.

        Returns:
            list[Country]: Lista de países obtenidos correctamente.
        """
        resultados = []
        inicio = time.time()

        with ThreadPoolExecutor(max_workers=5) as pool:
            futuros = {pool.submit(self.by_name, n): n for n in nombres}
            for f in as_completed(futuros):
                nombre = futuros[f]
                try:
                    pais = f.result()
                    if pais:
                        resultados.append(pais)
                        print(f"  ✔  {nombre} consultado.")
                except Exception as exc:
                    print(f"  ✘  '{nombre}' falló: {exc}")

        fin = time.time()
        print(f"Tiempo con concurrencia: {fin - inicio:.2f}s")

        return resultados

    def by_region(self, region: str) -> list[Country]:
        """
        Retorna todos los países de una región geográfica.

        Args:
            region (str): Región (africa, americas, asia, europe, oceania…).

        Returns:
            list[Country]: Lista de objetos Country.
        """
        url  = f"{self.base_url}/region/{region}"
        data = self._get(url)
        return [Country(item) for item in data]