from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

# Supabase DB functions
from database.supabase import (
    insert_health_data,
    get_today_health_data,
    get_weekly_health_data,
    update_user_goal
)

# Agents
from agents.health_agent import HealthMonitoringAgent
from agents.goal_agent import AdaptiveGoalAgent

app = FastAPI(title="Agentic Health AI Backend")

# -------------------- DATA MODEL --------------------

class HealthDataRequest(BaseModel):
    steps: int
    sleep_hours: float
    avg_heart_rate: int
    inactive_hours: float

# -------------------- BASIC CHECK --------------------

@app.get("/")
def root():
    return {"status": "Agentic AI Backend Running 🚀"}

# -------------------- RECEIVE DATA --------------------

@app.post("/health-data/{user_id}")
def receive_health_data(user_id: str, data: HealthDataRequest):
    """
    Receives health data from mobile app / watch
    """
    try:
        insert_health_data(user_id, data.dict())
        return {"message": "Health data stored successfully"}
    except Exception as e:
        print("❌ ERROR while inserting health data:", e)
        raise HTTPException(status_code=500, detail=str(e))

# -------------------- RUN AGENTS --------------------

@app.post("/run-agents/{user_id}")
def run_agents(user_id: str):
    """
    Runs Health Monitoring Agent + Adaptive Goal Agent
    """
    try:
        # Get today's health data
        today_data = get_today_health_data(user_id)
        if not today_data:
            raise HTTPException(status_code=404, detail="No health data found")

        HealthMonitoringAgent(user_id, today_data).run()

        # Get weekly data
        weekly_data = get_weekly_health_data(user_id)

        # Temporary static goal
        current_goal = 6000

        new_goal = AdaptiveGoalAgent(
            user_id=user_id,
            weekly_data=weekly_data,
            current_goal=current_goal
        ).adjust_goal()

        update_user_goal(user_id, new_goal)

        return {
            "message": "Agents executed successfully",
            "new_goal": new_goal
        }

    except HTTPException:
        raise
    except Exception as e:
        print("❌ ERROR while running agents:", e)
        raise HTTPException(status_code=500, detail=str(e))
