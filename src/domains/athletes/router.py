from http import HTTPStatus

from fastapi import APIRouter

from src.domains.athletes.schemas import AthleteSchema

athletes_routes = APIRouter(tags=["Athletes"])


@athletes_routes.post("/athletes", status_code=HTTPStatus.CREATED, response_model=AthleteSchema)
async def create_athlete(athlete: AthleteSchema):
    pass
