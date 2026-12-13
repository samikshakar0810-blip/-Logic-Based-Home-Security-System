"""Reusable demonstration scenarios."""
SCENARIOS = {
    "all_clear": {
        "description": "No sensors report a hazard; the property is occupied and disarmed.",
        "facts": {"owner_home", "day_time"},
        "expected": set(),
    },
    "intrusion_attempt": {
        "description": "The system is armed, the owner is away, and a door opens at night with motion.",
        "facts": {"system_armed", "owner_away", "night_time", "door_open", "motion_detected"},
        "expected": {"suspicious_activity", "intrusion_detected", "security_alert", "notify_owner", "alarm_triggered"},
    },
    "fire_detection": {
        "description": "The smoke sensor detects smoke.",
        "facts": {"smoke_detected", "owner_home"},
        "expected": {"fire_detected", "security_alert", "notify_owner", "alarm_triggered"},
    },
    "false_positive": {
        "description": "The owner is home and authorized movement causes a motion event.",
        "facts": {"motion_detected", "owner_home", "authorized_entry", "day_time"},
        "expected": {"false_positive"},
    },
}
