# services/rules_engine.py

class HealthRules:
    """
    Contains all health-related threshold logic.
    """

    @staticmethod
    def low_activity(data: dict) -> bool:
        return data.get("steps", 0) < 3000

    @staticmethod
    def poor_sleep(data: dict) -> bool:
        return data.get("sleep_hours", 0) < 6

    @staticmethod
    def high_heart_rate(data: dict) -> bool:
        return data.get("avg_heart_rate", 0) > 100

    @staticmethod
    def long_inactivity(data: dict) -> bool:
        return data.get("inactive_hours", 0) > 5


class StressRules:
    """
    Rules for detecting stress and recovery needs
    """

    @staticmethod
    def high_stress(data: dict) -> bool:
        return (
            data.get("avg_heart_rate", 0) > 95
            and data.get("sleep_hours", 0) < 6
        )

    @staticmethod
    def need_rest(data: dict) -> bool:
        return data.get("sleep_hours", 0) < 5

    @staticmethod
    def screen_break(data: dict) -> bool:
        return data.get("inactive_hours", 0) > 4
