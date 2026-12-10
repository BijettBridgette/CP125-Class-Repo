# Lab 03 Exercise 1: Pixel Brightness Checker
def count_bright_spots(pixels):
    if len(pixels) < 3:
        return 0
    
    bright_spots = 0
    for i in range(1, len(pixels) - 1):
        if pixels[i] > pixels[i - 1] and pixels[i] > pixels[i + 1]:
            bright_spots += 1
            
    return bright_spots
