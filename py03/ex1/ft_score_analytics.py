#!/usr/bin/env python3
import sys


def check_scores(scores: list[str | int]) -> list[int]:
    valid_scores = []

    for value in scores:
        try:
            score = int(value)
            valid_scores.append(score)
        except ValueError:
            print(f"Invalid parameter: {value}")
    return valid_scores


def score_analytics(scores: list[int]) -> None:
    print(f"Scores processed: {scores}")
    total_players: int = len(scores)
    print(f"Total players: {total_players}")
    total_score: int = sum(scores)
    print(f"Total score: {total_score}")
    average_score: float = total_score / total_players
    print(f"Average score: {round(average_score, 1)}")
    high_score: int = max(scores)
    print(f"High score: {high_score}")
    low_score: int = min(scores)
    print(f"Low score: {low_score}")
    score_range: int = high_score - low_score
    print(f"Score range: {score_range}")


def main():
    print("=== Player Score Analytics ===")
    valid_scores = check_scores(sys.argv[1:])
    if len(sys.argv) <= 1 or not valid_scores:
        print("No scores provided. Usage: python3 "
              "ft_score_analytics.py <score1> <score2> ...")
        return
    score_analytics(valid_scores)


if __name__ == "__main__":
    main()
