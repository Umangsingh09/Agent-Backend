

from services.rules_engine import HealthRules
from services.notifier import send_notification

class HealthMonitoringAgent:
    def __init__(self, user_id, health_data):
        self.user_id = user_id
        self.health_data = health_data

    def run(self):
        alerts = []

        if HealthRules.low_activity(self.health_data):
            alerts.append("Your activity is lower than usual today. A short walk can help.")

        if HealthRules.poor_sleep(self.health_data):
            alerts.append("Your sleep quality was poor last night. Try sleeping earlier today.")

        if HealthRules.high_heart_rate(self.health_data):
            alerts.append("Your heart rate seems elevated. Take some rest.")

        for alert in alerts:
            send_notification(self.user_id, alert)
