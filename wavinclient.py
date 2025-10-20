from wavinsentio.wavinsentio import WavinSentio
from wavinsentio import wavinsentio

class  WavinLocation():
  """
  Object containing Wavin Sentio's  API-methods.
  But focused on one location
  """

  def __init__(self, username, password):
    self.username = username
    self.password = password
    self.ws_api = wavinsentio.WavinSentio(username, password)
    self.locations = self.ws_api.get_locations()
    self.ulc = self.locations[0]

  def get_location_details(self):
    """
    Returns this location
              {
                'locationName': None,
                'name': 'Happy street 1',
                'registrationKey': 'ABCDE-FGHIJK-LMNO',
                'serialNumber': 281234567,
                'sortKey': 1,
                'ulc': '31234'
              }
    """
    return self.ulc

  def get_rooms(self):
    return self.ws_api.get_rooms(self.ulc['ulc'])

  def get_room_names(self):
    rooms = self.get_rooms()
    return list(map(lambda room: self.get_room_name(room), rooms))

  def get_room_name(self, room):
    return room["name"]

  def get_room_temperature(self, room):
    roomTemp = dict()
    roomTemp["name"] = room["name"]
    roomTemp["tempDesired"] = room["tempDesired"]
    roomTemp["tempCurrent"] = room["tempCurrent"]
    return roomTemp

  def get_all_room_temperatures(self):
    rooms = self.get_rooms()
    return map(lambda room: self.get_room_temperature(room), rooms)
