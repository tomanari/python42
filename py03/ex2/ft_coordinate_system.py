import math


def get_player_pos() -> tuple(float, float, float):
	while True:
		coord_input = input("Enter new coordinates as floats in format 'x,y,z': ")
		coord = coord_input.split(',')
		if len(coord) != 3:
			print("Invalid syntax")
			continue
		try:
