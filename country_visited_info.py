travel_log=[
    {"country":"france",
     "total_visited":6,
     "cities":["paris","lille","dijon"]
    },
    {"country":"germany",
     "total_visited":4,
     "cities":["hamburg","berlin","munich"]
    }
]
# travel_log+=[{"cities":"country"}]
# print(travel_log)
def add_new_country(country_visited,times_visited,cities_visited):
    new_contry={}
    new_contry["country"]=country_visited
    new_contry["total_visited"]=times_visited
    new_contry["cities"]=cities_visited
    travel_log.append(new_contry)

add_new_country("russia",5,["moscow","petersbourg","dynamo"])
print(travel_log)
