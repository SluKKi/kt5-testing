import allure
from httpx import Response

from models.petstore import Pet, PetStatus
from utils.clients.http.client import APIClient


class PetStoreClient(APIClient):
    base_path = '/pet'

    @allure.step('Creating new pet')
    def create_pet(self, payload: Pet) -> Response:
        return self.client.post(
            self.base_path,
            json=payload.model_dump(by_alias=True)
        )

    @allure.step('Updating existing pet')
    def update_pet(self, payload: Pet) -> Response:
        return self.client.put(
            self.base_path,
            json=payload.model_dump(by_alias=True)
        )

    @allure.step('Fetching pet "{pet_id}"')
    def get_pet(self, pet_id: int) -> Response:
        return self.client.get(f'{self.base_path}/{pet_id}')

    @allure.step('Deleting pet "{pet_id}"')
    def delete_pet(self, pet_id: int) -> Response:
        return self.client.delete(f'{self.base_path}/{pet_id}')

    @allure.step('Finding pets by status "{status}"')
    def find_pets_by_status(self, status: PetStatus) -> Response:
        return self.client.get(
            f'{self.base_path}/findByStatus',
            params={'status': status.value}
        )

