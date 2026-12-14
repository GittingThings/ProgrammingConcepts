
#Events that can happen in dungeon locations

from rich.console import Console
from rich.panel import Panel


class Event:
    def __init__(
        self,
        name,
        description,
        health_change=0,
        hunger_change=0,
        morality_change=0
    ):
        self.name = name
        self.description = description
        self.health_change = health_change
        self.hunger_change = hunger_change
        self.morality_change = morality_change
        self.has_happened = False

    def trigger(self, player):
        if self.has_happened:
            return

        console = Console()

        #Display event
        console.print(Panel(
            self.description,
            title=f"[bold yellow]{self.name}[/bold yellow]",
            border_style="yellow"
        ))

        #Apply stat changes
        player.health = max(0, min(100, player.health + self.health_change))
        player.hunger = max(0, min(100, player.hunger + self.hunger_change))
        player.morality = max(0, min(100, player.morality + self.morality_change))

        self.has_happened = True
