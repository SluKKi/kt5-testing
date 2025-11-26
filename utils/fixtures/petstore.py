import pytest

from base.api.petstore_api import PetStoreClient
from models.petstore import Pet
from settings import base_settings
from utils.clients.http.builder import get_http_client


@pytest.fixture(scope='class')
def class_petstore_client() -> PetStoreClient:
    client = get_http_client(base_url=base_settings.petstore_api_url)
    return PetStoreClient(client=client)


@pytest.fixture(scope='function')
def pet_payload() -> Pet:
    return Pet()


@pytest.fixture(scope='function')
def persisted_pet(class_petstore_client: PetStoreClient) -> Pet:
    response = class_petstore_client.create_pet(Pet())
    created_pet = Pet.model_validate(response.json())

    yield created_pet

    class_petstore_client.delete_pet(created_pet.id)

