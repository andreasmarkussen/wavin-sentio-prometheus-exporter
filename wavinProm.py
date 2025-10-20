#!/usr/bin/python
from prometheus_client import start_http_server, Summary, Gauge, Enum, Info
import wavin_home

import random
import time

# # Create a metric to track time spent and requests made.
# REQUEST_TIME = Summary('request_processing_seconds', 'Time spent processing request')

# # TEMP = Gauge('room_temp','The Temperature')
# # TEMP2 = Gauge('room_temp_actual','The Temperature',['room_name'])

home = wavin_home.get_home()
roomNames = home.get_room_names()
print("Rooms", roomNames)
wavin_room_actual = Gauge('wavin_heating_data',"Wavin Room Data", ['room_name','parameter'])

wavin_room_temp_current = Gauge('wavin_room_temp_current', "Current Room Temperature", ['room_name'])
wavin_room_temp_desired = Gauge('wavin_room_temp_desired', "Desired Room Temperature", ['room_name'])
wavin_room_temp_gap = Gauge('wavin_room_temp_gap', "Room Temperature Gap", ['room_name'])
wavin_room_humidity_current = Gauge(
    'wavin_room_humidity_current', "Current Room Humidity", ['room_name'])
wavin_room_heating_status_enum = Enum(
    'wavin_room_heating_status', 'Heating status', labelnames=['room_name'], states=['idle', 'heating'])
wavin_room_heating_profile_enum = Enum(
    'wavin_room_heating_profile', 'Heating profile', labelnames=['room_name'], states=['manual','normal', 'comfort', 'eco', 'extra'])

# for roomName in roomNames:
#     wavin_room_heating_status_dict[roomName] = Enum('wavin_room_heating_status_'+roomName, 'Heating status for ' + roomName, states=['idle', 'heating'])

def updateTemperatures():
  roomTemps = home.get_all_room_temperatures()
  for room in roomTemps:
    wavin_room_actual.labels(
      room['name'],'tempCurrent').set(room['tempCurrent'])
    wavin_room_actual.labels(
      room['name'], 'tempDesired').set(room['tempDesired'])
    wavin_room_actual.labels(
        room['name'], 'tempGap').set(round(room['tempCurrent']-room['tempDesired'], 1))
    wavin_room_temp_current.labels(
      room['name']).set(room['tempCurrent'])
    wavin_room_temp_desired.labels(
      room['name']).set(room['tempDesired'])
    wavin_room_temp_gap.labels(
        room['name']).set(round(room['tempCurrent']-room['tempDesired'], 1))
  pass

def updateHeatingDetails():
  rooms = home.get_rooms()
  for room in rooms:
    wavin_room_heating_status_enum.labels(room['name']).state(room["status"])
    wavin_room_heating_profile_enum.labels(room['name']).state(room["profile"])
    wavin_room_humidity_current.labels(
        room['name']).set(room["humidityCurrent"])

if __name__ == '__main__':
    # Start up the server to expose the metrics.
    start_http_server(8123)
   # Generate some requests.
    while True:        
        #TEMP.set(random.randint(10,20))
        updateTemperatures()
        updateHeatingDetails()
        #process_request(random.random())
        time.sleep(60)