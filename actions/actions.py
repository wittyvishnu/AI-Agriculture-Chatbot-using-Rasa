from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
import requests

# 🔥 Change this to your backend URL
BASE_URL = "http://localhost:5000"

# ===============================
# 🌡 Get Temperature
# ===============================
class ActionGetTemperature(Action):
    def name(self) -> Text:
        return "action_get_temperature"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        try:
            response = requests.get(f"{BASE_URL}/temperature")
            data = response.json()

            temperature = data.get("temperature", "unknown")
            dispatcher.utter_message(text=f"🌡 Current temperature is {temperature}°C")

        except Exception as e:
            dispatcher.utter_message(text="⚠ Unable to fetch temperature right now.")

        return []


# ===============================
# 💧 Get Moisture
# ===============================
class ActionGetMoisture(Action):
    def name(self) -> Text:
        return "action_get_moisture"

    def run(self, dispatcher, tracker, domain):

        try:
            response = requests.get(f"{BASE_URL}/moisture")
            data = response.json()

            moisture = data.get("moisture", "unknown")
            dispatcher.utter_message(text=f"💧 Soil moisture is {moisture}%")

        except:
            dispatcher.utter_message(text="⚠ Unable to fetch moisture data.")

        return []


# ===============================
# 🚿 Get Pump Status
# ===============================
class ActionGetPumpStatus(Action):
    def name(self) -> Text:
        return "action_get_pump_status"

    def run(self, dispatcher, tracker, domain):

        try:
            response = requests.get(f"{BASE_URL}/pump/status")
            data = response.json()

            status = data.get("status", "unknown")
            dispatcher.utter_message(text=f"🚿 Pump status: {status}")

        except:
            dispatcher.utter_message(text="⚠ Unable to get pump status.")

        return []


# ===============================
# 🔌 Turn ON Motor
# ===============================
class ActionTurnOnMotor(Action):
    def name(self) -> Text:
        return "action_turn_on_motor"

    def run(self, dispatcher, tracker, domain):

        try:
            response = requests.post(f"{BASE_URL}/motor/on")
            data = response.json()

            dispatcher.utter_message(text=f"✅ {data.get('message', 'Motor turned ON')}")

        except:
            dispatcher.utter_message(text="⚠ Failed to turn ON motor.")

        return []


# ===============================
# 🔌 Turn OFF Motor
# ===============================
class ActionTurnOffMotor(Action):
    def name(self) -> Text:
        return "action_turn_off_motor"

    def run(self, dispatcher, tracker, domain):

        try:
            response = requests.post(f"{BASE_URL}/motor/off")
            data = response.json()

            dispatcher.utter_message(text=f"🛑 {data.get('message', 'Motor turned OFF')}")

        except:
            dispatcher.utter_message(text="⚠ Failed to turn OFF motor.")

        return []


# ===============================
# ⚙ Set Automatic Mode
# ===============================
class ActionSetAutoMode(Action):
    def name(self) -> Text:
        return "action_set_auto_mode"

    def run(self, dispatcher, tracker, domain):

        try:
            response = requests.post(f"{BASE_URL}/mode/automatic")
            data = response.json()

            dispatcher.utter_message(text=f"⚙ {data.get('message', 'Automatic mode enabled')}")

        except:
            dispatcher.utter_message(text="⚠ Failed to enable automatic mode.")

        return []


# ===============================
# ⚙ Set Manual Mode
# ===============================
class ActionSetManualMode(Action):
    def name(self) -> Text:
        return "action_set_manual_mode"

    def run(self, dispatcher, tracker, domain):

        try:
            response = requests.post(f"{BASE_URL}/mode/manual")
            data = response.json()

            dispatcher.utter_message(text=f"⚙ {data.get('message', 'Manual mode enabled')}")

        except:
            dispatcher.utter_message(text="⚠ Failed to enable manual mode.")

        return []