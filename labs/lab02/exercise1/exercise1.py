import math

def time_to_minutes(hour, minute):
  return hour * 60 + minute

def calculate_parking_fee(minutes_parked):
  if minutes_parked <= 15:
    fee = 0
  else:
    extra_hours = math.ceil((minutes_parked - 60) / 60)
    fee = 3 + extra_hours * 2
  if fee > 20:
    fee = 20
  return fee

print(
    f"WXY 1234: {time_to_minutes(9, 2) - time_to_minutes(8, 50)} min,"
    f" RM{calculate_parking_fee(time_to_minutes(9, 2) - time_to_minutes(8, 50)):.2f}"
)
print(
    f"BKT 88: {time_to_minutes(12, 30) - time_to_minutes(10, 0)} min,"
    f" RM{calculate_parking_fee(time_to_minutes(12, 30) - time_to_minutes(10, 0)):.2f}"
)
print(
    f"SAB 7701: {time_to_minutes(20, 40) - time_to_minutes(9, 15)} min,"
    f" RM{calculate_parking_fee(time_to_minutes(20, 40) - time_to_minutes(9, 15)):.2f}"
)
