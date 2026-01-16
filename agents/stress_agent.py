# agents/stress_agent.py

from services.rules_engine import StressRules
from services.notifier import send_notification


class StressRecoveryAgent:
    """
    Detects stress and suggests recovery actions
    """

    def __init__(self, user_id: str, health_data: dict):
        self.user_id = user_id
        self.health_data = health_data

    def run(self):
        if StressRules.high_stress(self.health_data):
            send_notification(
                self.user_id,
                "You seem stressed. Try a 2-minute breathing exercise 😌"
            )

        if StressRules.need_rest(self.health_data):
            send_notification(
                self.user_id,
                "Your body needs rest. Consider taking a short break 🛌"
            )

        if StressRules.screen_break(self.health_data):
            send_notification(
                self.user_id,
                "You've been inactive for long. Take a screen break 👀"
            )
