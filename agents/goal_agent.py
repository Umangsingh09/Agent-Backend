

class AdaptiveGoalAgent:
    """
    Adjusts user goals dynamically based on recent behavior
    to prevent burnout and maintain motivation.
    """

    def __init__(self, user_id: str, weekly_data: list, current_goal: int):
        self.user_id = user_id
        self.weekly_data = weekly_data
        self.current_goal = current_goal

    def adjust_goal(self) -> int:
        if not self.weekly_data:
            return self.current_goal

        avg_steps = sum(day["steps"] for day in self.weekly_data) / len(self.weekly_data)

        
        if avg_steps < self.current_goal * 0.6:
            new_goal = int(self.current_goal * 0.85)

        
        elif avg_steps > self.current_goal * 1.2:
            new_goal = int(self.current_goal * 1.10)

    
        else:
            new_goal = self.current_goal

        return max(new_goal, 3000)  # minimum safe goal
