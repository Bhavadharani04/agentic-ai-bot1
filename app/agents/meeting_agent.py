from app.agents.weather_agent import is_weather_good
from app.db.database import get_meeting, create_meeting

def schedule_meeting(city, date, meeting_name):
    if is_weather_good(city) == "good":
        if get_meeting(date, meeting_name):
            return "Meeting already scheduled"
        else:
            create_meeting(date, meeting_name)
            return "Meeting scheduled successfully"
    else:
        return "Weather not good, meeting not scheduled"
