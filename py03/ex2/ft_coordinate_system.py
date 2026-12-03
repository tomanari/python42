#!/usr/bin/env python3
import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        coord_input = input("Enter coordinates as floats - format 'x,y,z': ")
        coord = coord_input.split(',')
        if len(coord) != 3:
            print("Invalid syntax")
            continue
        try:
            for c in range(len(coord)):
                coord[c] = float(coord[c])

        except ValueError as error:
            print(f"Error on parameter '{coord[c]}': {error}")
            continue
        coord = tuple(coord)
        return coord


def distance(a: tuple[float, float, float],
             b: tuple[float, float, float]) -> float:
    return math.sqrt((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2
                     + (b[2] - a[2]) ** 2)


def main() -> None:
    print("=== Game Coordinate System ===")
    print("Get a first set of coordinates")
    first = get_player_pos()
    print(f"Got first tuple: {first}")
    x, y, z = first
    print(f"It includes: x = {x}, y = {y}, z = {z}")
    print(f"Distance to center: {round(distance((0, 0, 0), first), 4)}")
    print("Get a second set of coordinates")
    second = get_player_pos()
    print(f"Distance between the 2 sets of coordinates: "
          f"{round(distance(first, second), 4)}")


if __name__ == "__main__":
    main()
