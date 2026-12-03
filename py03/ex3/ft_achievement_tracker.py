#!/usr/bin/env python3
import random


def gen_player_achievements():
    achievements = ["Crafting Genius", "Strategist", "World Savior",
                    "Speed Runner", "Survivor", "Master Explorer",
                    "Treasure Hunter", "Unstoppable", "First Steps",
                    "Collector Supreme", "Untouchable", "Sharp Mind",
                    "Boss Slayer"]

    print("=== Achievement Tracker System ===\n")
    p1 = set(random.sample(achievements, random.randint(4, 7)))
    p2 = set(random.sample(achievements, random.randint(4, 7)))
    p3 = set(random.sample(achievements, random.randint(4, 7)))
    p4 = set(random.sample(achievements, random.randint(4, 7)))

    print(f"Player Alice: {p1}")
    print(f"Player Bob: {p2}")
    print(f"Player Charlie: {p3}")
    print(f"Player Dylan: {p4}\n")

    print(f"All distinct achievements: {achievements}\n")

    common_a = p1 & p2 & p3 & p4
    print(f"Common achievements: {common_a}\n")

    print(f"Only Alice has: {p1 - p2 - p3 - p4}")
    print(f"Only Bob has: {p2 - p1 - p3 - p4}")
    print(f"Only Charlie has: {p3 - p2 - p1 - p4}")
    print(f"Only Dylan has: {p4 - p2 - p3 - p1}\n")

    print(f"Alice is missing: {set(achievements) - p1}")
    print(f"Bob is missing: {set(achievements) - p2}")
    print(f"Charlie is missing: {set(achievements) - p3}")
    print(f"Dylan is missing: {set(achievements) - p4}\n")


def main():
    gen_player_achievements()


if __name__ == "__main__":
    main()
