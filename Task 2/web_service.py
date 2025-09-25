import requests


class WebService:
    @staticmethod
    def get_data(url: str) -> dict:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
