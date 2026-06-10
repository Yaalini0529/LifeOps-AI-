from datetime import datetime
from typing import Any, Dict, List, Optional

from .db import conn, cursor
from models.roadmap_models import Roadmap, RoadmapPhase, RoadmapTask


def save_roadmap(conn, cursor, roadmap: Roadmap) -> int:
    cursor.execute(
        """
        INSERT INTO roadmaps (
            goal,
            goal_category,
            user_type,
            current_level,
            target_date,
            weekly_hours,
            notes,
            resources,
            progress,
            created_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            roadmap.goal,
            roadmap.goal_category,
            roadmap.user_type,
            roadmap.current_level,
            roadmap.target_date,
            roadmap.weekly_hours,
            roadmap.notes,
            roadmap.resources,
            roadmap.progress,
            roadmap.created_at,
        ),
    )
    roadmap_id = cursor.lastrowid

    for phase in roadmap.phases:
        cursor.execute(
            """
            INSERT INTO roadmap_phases (
                roadmap_id,
                phase_name,
                description,
                duration_weeks,
                progress,
                status,
                resources
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                roadmap_id,
                phase.phase_name,
                phase.description,
                phase.duration_weeks,
                phase.progress,
                phase.status,
                phase.resources,
            ),
        )
        phase_id = cursor.lastrowid

        for task in phase.tasks:
            cursor.execute(
                """
                INSERT INTO roadmap_tasks (
                    phase_id,
                    task_name,
                    completed,
                    deadline
                ) VALUES (?, ?, ?, ?)
                """,
                (
                    phase_id,
                    task.task_name,
                    task.completed,
                    task.deadline,
                ),
            )

    conn.commit()
    return roadmap_id


def get_all_roadmaps(cursor) -> List[Dict[str, Any]]:
    rows = cursor.execute(
        "SELECT id, goal, goal_category, user_type, current_level, target_date, weekly_hours, notes, resources, progress, created_at FROM roadmaps ORDER BY created_at DESC"
    ).fetchall()

    return [
        {
            "id": row[0],
            "goal": row[1],
            "goal_category": row[2],
            "user_type": row[3],
            "current_level": row[4],
            "target_date": row[5],
            "weekly_hours": row[6],
            "notes": row[7],
            "resources": row[8],
            "progress": row[9],
            "created_at": row[10],
        }
        for row in rows
    ]


def get_roadmap_detail(cursor, roadmap_id: int) -> Optional[Dict[str, Any]]:
    row = cursor.execute(
        "SELECT id, goal, goal_category, user_type, current_level, target_date, weekly_hours, notes, resources, progress, created_at FROM roadmaps WHERE id=?",
        (roadmap_id,),
    ).fetchone()
    if not row:
        return None

    roadmap = {
        "id": row[0],
        "goal": row[1],
        "goal_category": row[2],
        "user_type": row[3],
        "current_level": row[4],
        "target_date": row[5],
        "weekly_hours": row[6],
        "notes": row[7],
        "resources": row[8],
        "progress": row[9],
        "created_at": row[10],
        "phases": [],
    }

    phase_rows = cursor.execute(
        "SELECT id, phase_name, description, duration_weeks, progress, status, resources FROM roadmap_phases WHERE roadmap_id=? ORDER BY id",
        (roadmap_id,),
    ).fetchall()

    for phase in phase_rows:
        phase_id = phase[0]
        task_rows = cursor.execute(
            "SELECT id, task_name, completed, deadline FROM roadmap_tasks WHERE phase_id=? ORDER BY id",
            (phase_id,),
        ).fetchall()

        tasks = [
            {
                "id": task_row[0],
                "task_name": task_row[1],
                "completed": task_row[2],
                "deadline": task_row[3],
            }
            for task_row in task_rows
        ]

        roadmap["phases"].append(
            {
                "id": phase_id,
                "phase_name": phase[1],
                "description": phase[2],
                "duration_weeks": phase[3],
                "progress": phase[4],
                "status": phase[5],
                "resources": phase[6] if len(phase) > 6 else "",
                "tasks": tasks,
            }
        )

    return roadmap


def update_task_completion(conn, cursor, task_id: int, completed: int = 1) -> None:
    cursor.execute(
        "UPDATE roadmap_tasks SET completed=? WHERE id=?",
        (completed, task_id),
    )
    conn.commit()

    phase_id = cursor.execute(
        "SELECT phase_id FROM roadmap_tasks WHERE id=?",
        (task_id,),
    ).fetchone()[0]

    roadmap_id = sync_phase_progress(conn, cursor, phase_id)
    sync_roadmap_progress(conn, cursor, roadmap_id)


def sync_phase_progress(conn, cursor, phase_id: int) -> int:
    stats = cursor.execute(
        "SELECT COUNT(*), SUM(completed) FROM roadmap_tasks WHERE phase_id=?",
        (phase_id,),
    ).fetchone()
    total_tasks = stats[0] or 0
    completed_tasks = stats[1] or 0
    progress = int(round((completed_tasks / total_tasks) * 100)) if total_tasks else 0
    status = "Completed" if progress == 100 else "In Progress" if completed_tasks > 0 else "Not Started"

    cursor.execute(
        "UPDATE roadmap_phases SET progress=?, status=? WHERE id=?",
        (progress, status, phase_id),
    )
    conn.commit()

    roadmap_id = cursor.execute(
        "SELECT roadmap_id FROM roadmap_phases WHERE id=?",
        (phase_id,),
    ).fetchone()[0]
    return roadmap_id


def sync_roadmap_progress(conn, cursor, roadmap_id: int) -> None:
    rows = cursor.execute(
        "SELECT progress, duration_weeks FROM roadmap_phases WHERE roadmap_id=?",
        (roadmap_id,),
    ).fetchall()
    weighted_total = 0
    weight_sum = 0
    for phase_progress, duration_weeks in rows:
        weight = max(duration_weeks or 1, 1)
        weighted_total += (phase_progress or 0) * weight
        weight_sum += weight

    roadmap_progress = int(round(weighted_total / weight_sum)) if weight_sum else 0
    cursor.execute(
        "UPDATE roadmaps SET progress=? WHERE id=?",
        (roadmap_progress, roadmap_id),
    )
    conn.commit()


def get_latest_roadmap_summary(cursor) -> Optional[Dict[str, Any]]:
    roadmap_row = cursor.execute(
        "SELECT id, goal, progress, target_date FROM roadmaps ORDER BY created_at DESC LIMIT 1"
    ).fetchone()
    if not roadmap_row:
        return None

    roadmap = get_roadmap_detail(cursor, roadmap_row[0])
    if not roadmap:
        return None

    current_phase = "N/A"
    upcoming_task = "All tasks completed"
    for phase in roadmap["phases"]:
        if phase["progress"] < 100:
            current_phase = phase["phase_name"]
            for task in phase["tasks"]:
                if not task["completed"]:
                    upcoming_task = task["task_name"]
                    break
            break

    return {
        "goal": roadmap["goal"],
        "progress": roadmap["progress"],
        "current_phase": current_phase,
        "upcoming_task": upcoming_task,
        "target_date": roadmap["target_date"],
    }
