from framework.api.models.base import ApiModel


class ErrorResponse(ApiModel):
    message: str
