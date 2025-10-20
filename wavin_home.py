import wavinclient
from dotenv import load_dotenv, dotenv_values
from wavinsentio.wavinsentio import WavinSentio
from wavinsentio import wavinsentio
load_dotenv()

config = dotenv_values(".env")
#print("config", config)
username = config.get("WAVIN_USERNAME")
password = config.get("WAVIN_PASSWORD")

def get_home():
  location = wavinclient.WavinLocation(username=username, password=password)
  return location
  
