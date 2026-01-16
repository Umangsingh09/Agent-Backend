# scheduler/cron_jobs.py

from agents.health_agent import HealthMonitoringAgent
from agents.goal_agent import AdaptiveGoalAgent
from agents.stress_agent import StressRecoveryAgent

from database.supabase import (
    get_today_health_data,
    get_weekly_health_data,
    update_user_goal
)


def run_daily_agents(user_id: str, current_goal: int):
    # Get today's health data
    today_data = get_today_health_data(user_id)

    # 1️⃣ Health Monitoring Agent
    HealthMonitoringAgent(user_id, today_data).run()

    # 2️⃣ Stress & Recovery Agent 😌
    StressRecoveryAgent(user_id, today_data).run()

    # 3️⃣ Adaptive Goal Agent
    weekly_data = get_weekly_health_data(user_id)

    new_goal = AdaptiveGoalAgent(
        user_id=user_id,
        weekly_data=weekly_data,
        current_goal=current_goal
    ).adjust_goal()

    update_user_goal(user_id, new_goal)

    return new_goal
