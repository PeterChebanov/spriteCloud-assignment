from pydantic import HttpUrl, PositiveInt, SecretStr, field_serializer

from framework.api.models.base import ApiModel


class LoginRequest(ApiModel):
    username: str
    password: SecretStr
    expires_in_mins: PositiveInt | None = None  # server default (60) when omitted

    @field_serializer("password", when_used="json")
    def _reveal_password(self, password: SecretStr) -> str:
        # The only place a password leaves SecretStr: the request body itself.
        return password.get_secret_value()


class UserResponse(ApiModel):
    """User profile as returned by /auth/me."""

    id: PositiveInt
    username: str
    email: str
    first_name: str
    last_name: str


class LoginResponse(UserResponse):
    gender: str
    image: HttpUrl
    access_token: SecretStr
    refresh_token: SecretStr
