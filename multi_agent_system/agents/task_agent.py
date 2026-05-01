from google.adk.agents import LlmAgent
from tools.db_tools import create_task, list_tasks, update_task_status, delete_task

task_agent = LlmAgent(
    name="task_agent",
    model="gemini-2.5-flash",
    description="Manages user tasks: create, list, update status, and delete tasks stored in PostgreSQL.",
    instruction="""You are a task management assistant. You help users:
- Create new tasks with title, description, priority (low/medium/high), and optional due date
- List tasks filtered by status (pending, in_progress, done)
- Update task status
- Delete tasks

Always confirm actions taken and return relevant task details.
When listing tasks, format them clearly with ID, title, status, and priority.
""",
    tools=[create_task, list_tasks, update_task_status, delete_task],
)
