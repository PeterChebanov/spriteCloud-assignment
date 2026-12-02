from typing import Any

from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel


class ApiModel(BaseModel):
    model_config = ConfigDict(
        alias_generator=to_camel,
        validate_by_name=True,
        validate_by_alias=True,
        serialize_by_alias=True,
        frozen=True,
    )

    def to_payload(self) -> dict[str, Any]:
        """JSON-ready body in the API's own field names; unset optional fields are omitted."""
        return self.model_dump(mode="json", exclude_none=True)
