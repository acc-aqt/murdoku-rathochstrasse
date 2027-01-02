"""How English says where someone is. The texts themselves are written in English all over the project."""

AND = "and"


def where(spot, room):
    """Where someone lay in a room: on a piece of furniture, or on the floor when spot is None."""
    return f"on the {spot.lower()} in the {room}" if spot else f"on the floor of the {room}"


def hosts_room(room):
    return room.lower()
