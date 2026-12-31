"""Company model — one row of the companies waitlist table."""

from app.models.base import BaseModel


class Company(BaseModel):
    table = "companies"
    fields = ["company", "email", "plan"]
