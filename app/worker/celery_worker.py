from celery import Celery
from app.core.config import settings

celery_app = Celery(
    'tasks',
    broker=settings.CELERY_BROKER_URL,
    backend=settings.CELERY_RESULT_BACKEND
)

@celery_app.task
def send_email_task(email_data):
    # Logic to send email using the email service
    pass

@celery_app.task
def daily_summary_task(user_id):
    # Logic to send daily summary of overdue tasks to the user
    pass