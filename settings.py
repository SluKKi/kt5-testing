from pydantic_settings import BaseSettings, SettingsConfigDict


class TestUser(BaseSettings):
    email: str = ""
    password: str = ""


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file='.env',
        env_file_encoding='utf-8',
        env_nested_delimiter='.'
    )

    base_url: str
    petstore_base_url: str = 'https://petstore.swagger.io/v2'
    test_user: TestUser = TestUser()

    @property
    def api_url(self) -> str:
        return f'{self.base_url}/futurama'

    @property
    def petstore_api_url(self) -> str:
        return self.petstore_base_url.rstrip('/')


base_settings = Settings()
