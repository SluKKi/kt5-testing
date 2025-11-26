from http import HTTPStatus

import allure
import pytest

from base.api.petstore_api import PetStoreClient
from models.petstore import ApiResponse, Pet, PetStatus
from utils.assertions.base.solutions import assert_status_code
from utils.assertions.schema import validate_schema
from utils.fakers import random_string


@pytest.mark.petstore
@allure.feature('Petstore')
@allure.story('Pets API')
class TestPetstorePets:
    @allure.title('Create pet')
    def test_create_pet(
        self,
        class_petstore_client: PetStoreClient,
        pet_payload: Pet
    ):
        created_pet: Pet | None = None

        try:
            response = class_petstore_client.create_pet(pet_payload)
            json_response = response.json()
            created_pet = Pet.model_validate(json_response)

            assert_status_code(response.status_code, HTTPStatus.OK)
            validate_schema(json_response, Pet.model_json_schema())

            assert created_pet.model_dump(by_alias=True) == pet_payload.model_dump(by_alias=True)
        finally:
            if created_pet:
                class_petstore_client.delete_pet(created_pet.id)

    @allure.title('Get pet')
    def test_get_pet(
        self,
        class_petstore_client: PetStoreClient,
        persisted_pet: Pet
    ):
        response = class_petstore_client.get_pet(persisted_pet.id)
        json_response = response.json()
        fetched_pet = Pet.model_validate(json_response)

        assert_status_code(response.status_code, HTTPStatus.OK)
        validate_schema(json_response, Pet.model_json_schema())

        assert fetched_pet.model_dump(by_alias=True) == persisted_pet.model_dump(by_alias=True)

    @allure.title('Update pet')
    def test_update_pet(
        self,
        class_petstore_client: PetStoreClient,
        persisted_pet: Pet
    ):
        updated_payload = persisted_pet.model_copy(update={
            'name': random_string(),
            'status': PetStatus.PENDING
        })

        response = class_petstore_client.update_pet(updated_payload)
        json_response = response.json()
        updated_pet = Pet.model_validate(json_response)

        assert_status_code(response.status_code, HTTPStatus.OK)
        validate_schema(json_response, Pet.model_json_schema())

        assert updated_pet.model_dump(by_alias=True) == updated_payload.model_dump(by_alias=True)

    @allure.title('Delete pet')
    def test_delete_pet(self, class_petstore_client: PetStoreClient):
        created_pet = Pet()
        create_response = class_petstore_client.create_pet(created_pet)
        stored_pet = Pet.model_validate(create_response.json())

        delete_response = class_petstore_client.delete_pet(stored_pet.id)
        delete_json = delete_response.json()
        delete_result = ApiResponse.model_validate(delete_json)

        assert_status_code(delete_response.status_code, HTTPStatus.OK)
        validate_schema(delete_json, ApiResponse.model_json_schema())
        assert delete_result.message == str(stored_pet.id)

        get_response = class_petstore_client.get_pet(stored_pet.id)

        assert_status_code(get_response.status_code, HTTPStatus.NOT_FOUND)

