from enum import Enum

from pydantic import BaseModel, ConfigDict, Field

from utils.fakers import random_list_of_strings, random_number, random_string


class PetStatus(str, Enum):
    AVAILABLE = 'available'
    PENDING = 'pending'
    SOLD = 'sold'


class Category(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    id: int = Field(default_factory=random_number)
    name: str = Field(default_factory=random_string)


class Tag(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    id: int = Field(default_factory=random_number)
    name: str = Field(default_factory=random_string)


class Pet(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    id: int = Field(default_factory=random_number)
    category: Category | None = None
    name: str = Field(default_factory=random_string)
    photo_urls: list[str] = Field(
        default_factory=random_list_of_strings,
        alias='photoUrls'
    )
    tags: list[Tag] = Field(default_factory=list)
    status: PetStatus = Field(default=PetStatus.AVAILABLE)


class ApiResponse(BaseModel):
    code: int | None = None
    type: str | None = None
    message: str | None = None

