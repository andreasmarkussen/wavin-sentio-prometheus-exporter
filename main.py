import wavin_home
import json
import wavinclient

# homeLocation = wavinclient.WavinLocation(username=username, password=password)
homeLocation = wavin_home.get_home()
print("\nHome:\n", homeLocation.get_location_details())
print("\First room\n:")
roomsResponseObj = homeLocation.get_rooms()
json_object = json.dumps(dictionary, indent=4)
with open("sample.json", "w") as outfile:
  outfile.write(roomsResponseObj)



print(json.dumps(roomsResponseObj[0], indent=2))
print("Room Names", homeLocation.get_room_names())
print("\nRoom names:\n")
for room in roomsResponseObj:
  print("Room name:", room['name'], " desired temp", room['tempDesired'], " current temp: ", room["tempCurrent"])


roomTempsObj = homeLocation.get_all_room_temperatures()
print(roomTempsObj)
for roomTemp in roomTempsObj:
    print("Room", roomTemp)