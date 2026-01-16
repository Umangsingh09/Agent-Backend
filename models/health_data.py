

class HealthData:
    def __init__(
        self,
        steps: int,
        sleep_hours: float,
        avg_heart_rate: int,
        inactive_hours: float
    ):
        self.steps = steps
        self.sleep_hours = sleep_hours
        self.avg_heart_rate = avg_heart_rate
        self.inactive_hours = inactive_hours

    def to_dict(self):
        return {
            "steps": self.steps,
            "sleep_hours": self.sleep_hours,
            "avg_heart_rate": self.avg_heart_rate,
            "inactive_hours": self.inactive_hours
        }
