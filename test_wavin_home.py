import wavin_home
import json

homeLocation = wavin_home.get_home()

def test_get_temp():
  assert 1==1

def test_save_json_to_file_for_sample_data():
    dictionary = homeLocation.get_rooms()
    json_object = json.dumps(dictionary, indent=4)
      # Writing to sample.json
    with open("sample_rooms_file.json", "w") as outfile:
        outfile.write(json_object)


def test_get_client():
  home = homeLocation.get_location_details()
  assert len(home['name']) > 5
  pass
  

def test_get_all_room_temperatures():
  room_temps = homeLocation.get_all_room_temperatures()
  assert len(list(room_temps)) > 5

def test_room_names():
  room_names = homeLocation.get_room_names()
  assert len(room_names) > 5
  pass