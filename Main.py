#Main file for the dungeon game
import world
import utility
import decisions
from player import Player
from rich.console import Console
from rich.panel import Panel
from rich.rule import Rule


def main():
    console = Console()
    player = Player()

    #Introduction
    console.print(Panel(
        "[bold red]Let's go on a fun adventure that totally won't include any kind of trauma![/bold red]\n\n"
        "Prepare yourself for the dungeon.",
        title="Dungeon Adventure",
        border_style="red",
        padding=(1, 2)
    ))
    input("\nPress enter to continue...")
    console.print(Rule())

    world.entrance.describe(player)

    #Ask whether the player wants to enter
    while True:
        answer = utility.get_choice(
            "Are you really sure you want to head in anyways? (yes/no): "
        )

        if answer == "yes":
            console.print("[bold green]Well, live fast die young as they say...[/bold green]")
            break

        elif answer == "no":
            console.print("[bold yellow]Oh, thank god. You leave and most possibly live a very happy life. The end.[/bold yellow]")
            return

        else:
            console.print("[bold red]It's a yes or no question, punk.[/bold red]")

    #Start in the first room
    current_location = world.first_room
    visited_locations = {world.entrance, world.first_room}

    current_location.describe(player)

    #Main gameplay
    while player.health > 0:
        utility.show_actions()
        action = utility.get_choice("What do you want to do? ")

        current_location, keep_playing = decisions.handle_action(
            action,
            player,
            current_location,
            visited_locations
        )

        if not keep_playing:
            break

    if player.health <= 0:
        console.print(Panel(
            "[bold red]You have run out of Health. Your adventure ends here.[/bold red]",
            title="Game Over",
            border_style="red"
        ))


if __name__ == "__main__":
    main()
