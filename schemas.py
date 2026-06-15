from pydantic import BaseModel


class ProjectInfo(BaseModel):
    project_type: str | None = None
    business_goal: str | None = None
    target_audience: str | None = None
    required_features: str | None = None
    reference_website: str | None = None
    budget: str | None = None
    timeline: str | None = None