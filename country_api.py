import requests
from requests.exceptions import HTTPError, ConnectionError, Timeout
from country import Country


BASE_URL = "https://restcountries.com/v3.1"


class CountryAPI:
    """Cliente para consumir la API pública de RestCountries."""

    def __init__(self, base_url: str = BASE_URL):
        self.base_url = base_url

    def _get(self, url: str) -> list[dict]:
        """
        Método interno que ejecuta el GET y maneja todos los errores.
        El main nunca ve requests ni excepciones HTTP.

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
        return Country(data[0])   # primer resultado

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