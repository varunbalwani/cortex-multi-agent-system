"""Task and Note CRUD tools backed by PostgreSQL."""
import datetime
from typing import Optional
from db.models import SessionLocal, Task, Note


# ── Task Tools ──────────────────────────────────────────────────────────────

def create_task(title: str, description: str = "", priority: str = "medium", due_date: str = "") -> dict:
    """Create a new task. due_date format: YYYY-MM-DD"""
    db = SessionLocal()
    try:
        parsed_due = None
        if due_date:
            parsed_due = datetime.datetime.strptime(due_date, "%Y-%m-%d")
        task = Task(title=title, description=description, priority=priority, due_date=parsed_due)
        db.add(task)
        db.commit()
        db.refresh(task)
        return {"id": task.id, "title": task.title, "status": task.status, "priority": task.priority, "due_date": str(task.due_date)}
    finally:
        db.close()


def list_tasks(status: str = "") -> list[dict]:
    """List all tasks, optionally filtered by status (pending/in_progress/done)."""
    db = SessionLocal()
    try:
        query = db.query(Task)
        if status:
            query = query.filter(Task.status == status)
        tasks = query.order_by(Task.created_at.desc()).all()
        return [{"id": t.id, "title": t.title, "status": t.status, "priority": t.priority, "due_date": str(t.due_date)} for t in tasks]
    finally:
        db.close()


def update_task_status(task_id: str, status: str) -> dict:
    """Update task status. Valid values: pending, in_progress, done."""
    db = SessionLocal()
    try:
        task = db.query(Task).filter(Task.id == task_id).first()
        if not task:
            return {"error": f"Task {task_id} not found"}
        task.status = status
        task.updated_at = datetime.datetime.utcnow()
        db.commit()
        return {"id": task.id, "title": task.title, "status": task.status}
    finally:
        db.close()


def delete_task(task_id: str) -> dict:
    """Delete a task by ID."""
    db = SessionLocal()
    try:
        task = db.query(Task).filter(Task.id == task_id).first()
        if not task:
            return {"error": f"Task {task_id} not found"}
        db.delete(task)
        db.commit()
        return {"deleted": task_id}
    finally:
        db.close()


# ── Note Tools ───────────────────────────────────────────────────────────────

def create_note(title: str, content: str, tags: str = "") -> dict:
    """Create a new note. tags is a comma-separated string."""
    db = SessionLocal()
    try:
        note = Note(title=title, content=content, tags=tags)
        db.add(note)
        db.commit()
        db.refresh(note)
        return {"id": note.id, "title": note.title, "tags": note.tags}
    finally:
        db.close()


def list_notes(tag: str = "") -> list[dict]:
    """List all notes, optionally filtered by tag."""
    db = SessionLocal()
    try:
        query = db.query(Note)
        if tag:
            query = query.filter(Note.tags.ilike(f"%{tag}%"))
        notes = query.order_by(Note.created_at.desc()).all()
        return [{"id": n.id, "title": n.title, "content": n.content[:200], "tags": n.tags} for n in notes]
    finally:
        db.close()


def get_note(note_id: str) -> dict:
    """Get full content of a note by ID."""
    db = SessionLocal()
    try:
        note = db.query(Note).filter(Note.id == note_id).first()
        if not note:
            return {"error": f"Note {note_id} not found"}
        return {"id": note.id, "title": note.title, "content": note.content, "tags": note.tags}
    finally:
        db.close()


def delete_note(note_id: str) -> dict:
    """Delete a note by ID."""
    db = SessionLocal()
    try:
        note = db.query(Note).filter(Note.id == note_id).first()
        if not note:
            return {"error": f"Note {note_id} not found"}
        db.delete(note)
        db.commit()
        return {"deleted": note_id}
    finally:
        db.close()
