# Lab 03 Exercise 5: Race Overtake Detector
def find_position(checkpoint, car_number):
  return checkpoint.index(car_number)


def did_overtake(checkpoint1, checkpoint2, car1, car2):
  pos1_before = find_position(checkpoint1, car1)
  pos2_before = find_position(checkpoint1, car2)

  pos1_after = find_position(checkpoint2, car1)
  pos2_after = find_position(checkpoint2, car2)

  return (pos1_before > pos2_before) and (pos1_after < pos2_after)
