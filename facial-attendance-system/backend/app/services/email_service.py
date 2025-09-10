from fastapi import BackgroundTasks, HTTPException
from fastapi_mail import FastMail, MessageSchema, ConnectionConfig
from pydantic import EmailStr
from typing import List

class EmailService:
    def __init__(self, config: ConnectionConfig):
        self.mail = FastMail(config)

    async def send_email(self, email: EmailStr, subject: str, message: str, background_tasks: BackgroundTasks):
        message = MessageSchema(
            subject=subject,
            recipients=[email],
            body=message,
            subtype="html"
        )
        background_tasks.add_task(self.mail.send_message, message)

    async def send_bulk_emails(self, emails: List[EmailStr], subject: str, message: str, background_tasks: BackgroundTasks):
        for email in emails:
            await self.send_email(email, subject, message, background_tasks)