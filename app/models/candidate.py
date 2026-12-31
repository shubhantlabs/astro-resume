"""Candidate model — one row of the candidates table."""

from app.models.base import BaseModel


class Candidate(BaseModel):
    table = "candidates"
    fields = ["name", "dob", "birth_time", "birth_place", "astro_score"]
