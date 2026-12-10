# Lab 03 Exercise 3: Cinema Seat Finder
def has_adjacent_seats(seat) :
    for i in range (len(seat)-1) :
        if seat[i] == 0 and seat[i-1] == 0 :
            return True
    return False