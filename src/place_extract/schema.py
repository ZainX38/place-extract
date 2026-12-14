"""Place Details: what every Extractor must return, validated by Pydantic."""

from typing import Annotated

from pydantic import BaseModel, ConfigDict, StringConstraints

E164 = Annotated[str, StringConstraints(pattern=r"^\+[1-9]\d{6,14}$")]


class PlaceDetails(BaseModel):
    """Fields an Extractor found on a Page. None means the Extractor found nothing."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    phone: E164 | None = None
