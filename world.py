
#Location class and dungeon layout

from events import Event
from rich.console import Console
from rich.panel import Panel


class Location:
    def __init__(self, name, description, event=None):
        self.name = name
        self.description = description
        self.exits = {}
        self.event = event

    def add_exit(self, direction, location):
        self.exits[direction] = location

    def describe(self, player):
        console = Console()

        #Room description
        console.print(Panel(
            self.description.strip(),
            title=f"[bold cyan]{self.name}[/bold cyan]",
            border_style="cyan",
            padding=(1, 2)
        ))

        if self.event:
            self.event.trigger(player)


#Events
left_event = Event(
    "Flickering Flame",
    "The flame ahead suddenly bursts outward. You stumble back and burn your hand -10 health",
    health_change=-10
)

right_event = Event(
    "Putrid Air",
    "The foul air makes you cough violently. You feel weaker -5 health",
    health_change=-5
)

middle_event = Event(
    "Loose Staircase",
    "The stone floor shifts beneath your foot. You quickly scramble and exert yourself attempting to not to get swalloed -5 hunger",
    hunger_change=10
)


#Locations
entrance = Location(
    "Dungeon Entrance",
    """
After weeks of travel, you finally reach the fabled and notorious dungeon
the probably godlike dragon calls home.

Carved into the side of a mountain, an archway stands, its interior
completely obscured by darkness.

A resounding roar can be heard deep within. The smell of sulfur fills
your nostrils, as guttural screams of presumed adventurers soon follow.

Uhh, do we really gotta go in there personally?
"""
)

first_room = Location(
    "First Dungeon Room",
    """
You enter into the dusty crevice of the mountain as the darkness envelops you.

The air is putrid. You pull out your handy torch and set it ablaze
to take note of your surroundings.

You find yourself in a rounded stone room with three archways:
one to the left, one to the right, and one straight ahead.
"""
)

left_corridor = Location(
    "Left Corridor",
    """
You follow the faint glow down the left corridor.

The stone walls gradually become warmer, and a flickering orange light
dances against the walls ahead.
""",
    event=left_event
)

right_corridor = Location(
    "Right Corridor",
    """
You cautiously approach the source of the putrid smell.

The air grows increasingly foul as you travel further down the corridor.

Something ahead appears to be rotting.
""",
    event=right_event
)

middle_corridor = Location(
    "Middle Corridor",
    """
You descend the stone staircase into obscurity.

The air becomes colder with every step, and faint sounds of movement
echo somewhere below.
""",
    event=middle_event
)


#Connections between locations
first_room.add_exit("left", left_corridor)
first_room.add_exit("right", right_corridor)
first_room.add_exit("middle", middle_corridor)
first_room.add_exit("back", entrance)

left_corridor.add_exit("back", first_room)
right_corridor.add_exit("back", first_room)
middle_corridor.add_exit("back", first_room)
