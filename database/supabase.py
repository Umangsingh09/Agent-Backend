

from supabase import create_client, Client


SUPABASE_URL = "https://pwpqkqxbzkinycrstkkt.supabase.co"
SUPABASE_KEY = "sb_publishable_drUfi5zzXLXTwI9MGUGwVg_2Ws20Y9d" 

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)



def insert_health_data(user_id: str, data: dict):
    return supabase.table("health_data").insert({
        "user_id": user_id,
        "steps": data.get("steps"),
        "sleep_hours": data.get("sleep_hours"),
        "avg_heart_rate": data.get("avg_heart_rate"),
        "inactive_hours": data.get("inactive_hours")
    }).execute()


def get_today_health_data(user_id: str):
    response = supabase.table("health_data") \
        .select("*") \
        .eq("user_id", user_id) \
        .order("created_at", desc=True) \
        .limit(1) \
        .execute()

    return response.data[0] if response.data else {}


def get_weekly_health_data(user_id: str):
    response = supabase.table("health_data") \
        .select("steps") \
        .eq("user_id", user_id) \
        .limit(7) \
        .execute()

    return response.data




def update_user_goal(user_id: str, new_goal: int):
    return supabase.table("users") \
        .update({"daily_goal": new_goal}) \
        .eq("id", user_id) \
        .execute()
