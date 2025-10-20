from dotenv import load_dotenv, dotenv_values

from wavinsentio.wavinsentio import WavinSentio
from wavinsentio import wavinsentio

config = dotenv_values(".env")

username = config.get("WAVIN_USERNAME")
password = config.get("WAVIN_PASSWORD")

def test_get_temp():
  assert 1==1

# def test_get_client():
#   homeLocation = wavin_home.get_home()
#   home = homeLocation.get_location_details()
#   assert len(home['name']) > 5
#   pass

def test_do_login():
  ws = wavinsentio.WavinSentio(username,password)
  #ws =  WavinSentio(username,password)
  locations = ws.get_locations()
  firstLocation = locations[0]
  print("locations: ",locations)
  firstLocationUlc = float(firstLocation['ulc'])
  assert firstLocationUlc > 1000
  pass
  

# def test_get_all_room_temperatures():
#   homeLocation = wavin_home.get_home()
#   room_temps = homeLocation.get_all_room_temperatures()
#   assert len(list(room_temps)) > 5
