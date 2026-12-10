# Lab 03 Exercise 2: Subway Station Hop Counter
def find_station(stations, station_name) :
    for i in range(len(stations)) :
        if stations [i] == station_name :
            return i
    return -1

def count_stops(stations,start_station,end_station) :
    start = find_station(stations,start_station)
    end = find_station(stations, end_station)

    if start == -1 or end == -1 :
        return -1
    else :
        stop = end - start
    return stop