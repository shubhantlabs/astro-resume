"""CandidateController — API actions for Candidate records."""

from app.controllers.base_controller import BaseController
from app.models.candidate import Candidate


class CandidateController(BaseController):
    model = Candidate
