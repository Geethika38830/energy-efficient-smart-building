def control_system(occupancy):
    if occupancy == 1:
        return {
            "lights": "ON",
            "ac": "ON",
            "ventilation": "HIGH"
        }
    else:
        return {
            "lights": "OFF",
            "ac": "OFF",
            "ventilation": "LOW"
        }
