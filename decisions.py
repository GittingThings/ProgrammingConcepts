#Player action and movement logic

import utility


def move_player(player, current_location, visited_locations):
    if not current_location.exits:
        print("There are no paths leading out of this room.")
        return current_location

    print("\nAvailable paths:")
    for direction in current_location.exits:
        print(f"- {direction}")

    direction = utility.get_choice("Which path do you take? ")

    if direction not in current_location.exits:
        print("That isn't one of the available paths.")
        return current_location

    next_location = current_location.exits[direction]

#Only entering a location for the first time advances the day.
    if next_location not in visited_locations:
        player.advance_day()
        visited_locations.add(next_location)

    next_location.describe(player)
    return next_location


def handle_action(action, player, current_location, visited_locations):
    if action == "look":
        current_location.describe(player)

    elif action == "move":
        current_location = move_player(
            player,
            current_location,
            visited_locations
        )

    elif action == "use":
        player.use_item()

    elif action == "inventory":
        player.display_inventory()

    elif action == "stats":
        player.display_stats()

    elif action == "quit":
        print("You leave the dungeon adventure for another day.")
        return current_location, False

    else:
        print("Please choose one of the listed actions.")

    return current_location, True