"""CompanyController — API actions for Company records."""

from app.controllers.base_controller import BaseController
from app.models.company import Company


class CompanyController(BaseController):
    model = Company
