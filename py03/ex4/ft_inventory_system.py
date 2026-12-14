#!/usr/bin/env python3
import sys


def parse_dict(args: list[str], idx: int, inv: dict[str, int]) -> None:
    if idx >= len(args):
        return

    arg = args[idx]
    if ":" not in arg:
        print(f"Error - invalid parameter '{arg}'")
        parse_dict(args, idx + 1, inv)
        return

    item, qty_str = arg.split(":", 1)

    if not item:
        print("Error: item can´t be empty!")
        parse_dict(args, idx + 1, inv)
        return

    try:
        qty = int(qty_str)
        if qty < 0:
            raise ValueError("Quantity can´t be negative")
    except ValueError as e:
        print(f"Quantity error for '{item}': {e}")
        parse_dict(args, idx + 1, inv)
        return

    inv[item] = qty
    parse_dict(args, idx + 1, inv)


def print_percentages_dict(
    items: list[str], idx: int, inv: dict[str, int], total: int
) -> None:
    if idx >= len(items):
        return

    item = items[idx]
    pct = (inv[item] / total) * 100
    print(f"Item {item} represents {pct:.1f}%")
    print_percentages_dict(items, idx + 1, inv, total)


def find_bounds_dict(
    items: list[str], idx: int, inv: dict[str, int], most: str, least: str
) -> tuple[str, str]:
    if idx >= len(items):
        return most, least

    item = items[idx]

    if inv[item] > inv[most]:
        most = item
    if inv[item] < inv[least]:
        least = item

    return find_bounds_dict(items, idx + 1, inv, most, least)


def analyze_inventory(args: list[str]) -> None:
    print("=== Inventory System Analysis ===")

    if not args:
        print(
            "At the beginning of the game, "
            "your inventory is usually empty"
            )
        return

    inventory: dict[str, int] = {}
    parse_dict(args, 1, inventory)

    if not inventory:
        print("No valid inventory items found.")
        return

    items_list = list(inventory.keys())
    total_qty = sum(inventory.values())

    print(f"Got inventory: {inventory}")
    print(f"Item list: {items_list}")
    print(f"Total quantity of the {len(items_list)} items: {total_qty}")

    if total_qty > 0:
        print_percentages_dict(items_list, 0, inventory, total_qty)
    else:
        print("Can´t calculate percentages: "
              "total quantity is zero.")

    most, least = find_bounds_dict(
        items_list, 1, inventory, items_list[0], items_list[0]
    )

    print(f"Item most abundant: {most} with quantity {inventory[most]}")
    print(f"Item least abundant: {least} with quantity {inventory[least]}")

    inventory["magic_item"] = 1
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    analyze_inventory(sys.argv)
