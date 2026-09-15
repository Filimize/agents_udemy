from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field
import os
import requests

class PushNotificationInput(BaseModel):
    title: str = Field(..., description="The title of the push notification")
    message: str = Field(..., description="The message body of the push notification")

class MyCustomTool(BaseTool):
    name = "push_notification_tool"
    description = "A tool to send push notifications"
    args_schema: Type[BaseModel] = PushNotificationInput

    def _run(self, message: str, title: str) -> str:
        # Here you would implement the logic to send a push notification
        # For demonstration purposes, we'll just print the message and title
        return f"Push notification sent with title: '{title}' and message: '{message}'"