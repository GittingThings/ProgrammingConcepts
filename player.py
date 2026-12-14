
#Player and item mechanics

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.progress import Progress, BarColumn, TextColumn


class Item:
    def __init__(self, name, hunger_restore=0, health_restore=0):
        self.name = name
        self.hunger_restore = hunger_restore
        self.health_restore = health_restore

    def use(self, player):
        console = Console()

        player.hunger = max(0, player.hunger - self.hunger_restore)
        player.health = min(100, player.health + self.health_restore)

        console.print(f"\n[bold green]You use {self.name}.[/bold green]")

        if self.hunger_restore > 0:
            console.print(f"[yellow]Hunger decreases by {self.hunger_restore}.[/yellow]")

        if self.health_restore > 0:
            console.print(f"[green]Health increases by {self.health_restore}.[/green]")


class Player:
    def __init__(self):
        self.health = 100
        self.hunger = 50
        self.morality = 50
        self.day = 1

        self.inventory = [
            Item("Ration", hunger_restore=25),
            Item("Ration", hunger_restore=25),
            Item("Small Healing Potion", health_restore=20)
        ]

    def display_stats(self):
        console = Console()

        #Player stats
        console.print(Panel(
            f"Day: {self.day}\n"
            f"Health: {self.health}/100\n"
            f"Hunger: {self.hunger}/100\n"
            f"Morality: {self.morality}/100",
            title="Player Stats",
            border_style="green"
        ))

        #Stat bars
        with Progress(
            TextColumn("[bold]{task.description}"),
            BarColumn(),
            TextColumn("{task.completed:.0f}/{task.total:.0f}"),
            console=console
        ) as progress:
            progress.add_task("Health", total=100, completed=self.health)
            progress.add_task("Hunger", total=100, completed=self.hunger)
            progress.add_task("Morality", total=100, completed=self.morality)

        if self.health < 20:
            console.print("[bold red]Okay yeah, a light looks like it could knock you over.[/bold red]")
        elif self.health < 50:
            console.print("[yellow]Pretty beat up, but you can still keep going.[/yellow]")
        elif self.health > 80:
            console.print("[green]You're fine, physically. Mentally? Varies from moment to moment.[/green]")

    def display_inventory(self):
        console = Console()

        #Inventory table
        table = Table(title="Inventory", border_style="cyan")
        table.add_column("#", justify="right", style="dim")
        table.add_column("Item", style="cyan")

        if not self.inventory:
            console.print("[italic]Your inventory is empty.[/italic]")
            return

        for number, item in enumerate(self.inventory, start=1):
            table.add_row(str(number), item.name)

        console.print(table)

    def use_item(self):
        self.display_inventory()

        if not self.inventory:
            return

        choice = input("Which item do you want to use? Enter its number: ").strip()

        if not choice.isdigit():
            print("Please enter an item number.")
            return

        index = int(choice) - 1

        if index < 0 or index >= len(self.inventory):
            print("That item number isn't in your inventory.")
            return

        item = self.inventory.pop(index)
        item.use(self)

    def advance_day(self):
        console = Console()

        self.day += 1
        self.hunger = min(100, self.hunger + 15)

        console.print(f"\n[bold yellow]Day {self.day} begins. Hunger: {self.hunger}/100[/bold yellow]")

        if self.hunger == 100:
            self.health = max(0, self.health - 10)
            console.print("[bold red]You're starving. You lose 10 Health.[/bold red]")
