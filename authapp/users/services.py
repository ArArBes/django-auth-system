from rest_framework_simplejwt.tokens import RefreshToken
from dataclasses import dataclass


from .models import User


@dataclass(frozen=True)
class TokenPare:
    access_token: str
    refresh_token: str


def get_token_pare_for_user(user: User) -> TokenPare:
    refresh = RefreshToken.for_user(user)

    return TokenPare(
        access_token=str(refresh.access_token),
        refresh_token=str(refresh),
    )
