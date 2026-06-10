from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class RoadmapTask:
    id: Optional[int]
    phase_id: Optional[int]
    task_name: str
    completed: int = 0
    deadline: str = ""


@dataclass
class RoadmapPhase:
    id: Optional[int]
    roadmap_id: Optional[int]
    phase_name: str
    description: str
    duration_weeks: int
    progress: int = 0
    status: str = "Not Started"
    tasks: List[RoadmapTask] = field(default_factory=list)
    resources: str = ""


@dataclass
class Roadmap:
    id: Optional[int]
    goal: str
    goal_category: str
    user_type: str
    current_level: str
    target_date: str
    weekly_hours: int
    notes: str
    resources: str = ""
    progress: int = 0
    created_at: str = ""
    phases: List[RoadmapPhase] = field(default_factory=list)
