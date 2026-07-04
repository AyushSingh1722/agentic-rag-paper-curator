from typing import Annotated

from fastapi import Depends, Request

from .config import Settings, get_settings


def get_request_settings(request: Request) -> Settings:
    settings = getattr(request.app.state, "settings", None)
    if settings is not None:
        return settings
    return get_settings()


SettingsDep = Annotated[Settings, Depends(get_request_settings)]
