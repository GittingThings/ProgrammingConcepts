import pytest
from player import Player, Item
from events import Event
from world import Location
import utility

#Various testing via pytest for various big mechanics



#Stats
def test_health(capsys):
    player = Player()
    player.display_stats()
    output = capsys.readouterr().out

    assert "Health: 100/100" in output


def test_hunger(capsys):
    player = Player()
    player.display_stats()
    output = capsys.readouterr().out

    assert "Hunger: 50/100" in output


def test_morality(capsys):
    player = Player()
    player.display_stats()
    output = capsys.readouterr().out

    assert "Morality: 50/100" in output


#Items
def test_item_hunger():
    player = Player()
    item = Item("Dungeon Ration", hunger_restore=25)

    item.use(player)

    assert player.hunger == 25


def test_item_health():
    player = Player()
    player.health = 50
    item = Item("Small Healing Potion", health_restore=20)

    item.use(player)

    assert player.health == 70


def test_item_max_health():
    player = Player()
    player.health = 90
    item = Item("Small Healing Potion", health_restore=20)

    item.use(player)

    assert player.health == 100


#Time
def test_advance_day():
    player = Player()

    player.advance_day()

    assert player.day == 2
    assert player.hunger == 65


def test_starvation():
    player = Player()
    player.hunger = 100

    player.advance_day()

    assert player.health == 90


#Events
def test_event_health():
    player = Player()
    event = Event("Test Event", "You get hurt.", health_change=-10)

    event.trigger(player)

    assert player.health == 90


def test_event_hunger():
    player = Player()
    event = Event("Test Event", "You get hungry.", hunger_change=10)

    event.trigger(player)

    assert player.hunger == 60


def test_event_morality():
    player = Player()
    event = Event("Test Event", "You feel guilty.", morality_change=-10)

    event.trigger(player)

    assert player.morality == 40


def test_event_only_happens_once():
    player = Player()
    event = Event("Test Event", "You get hurt.", health_change=-10)

    event.trigger(player)
    event.trigger(player)

    assert player.health == 90


#Locations
def test_location_description(capsys):
    location = Location("Test Room", "This is a test room.")
    player = Player()

    location.describe(player)
    output = capsys.readouterr().out

    assert "Test Room" in output
    assert "This is a test room." in output


#Utility
def test_show_actions(capsys):
    utility.show_actions()
    output = capsys.readouterr().out

    assert "look, move, use, inventory, stats, quit" in output
