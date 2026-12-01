from strands import tool

@tool
def lookup_rule(topic: str) -> str:
    """Look up rules from the game's rule book.

    Args:
        topic: The topic to search for (e.g. 'combat', 'magic', 'skill checks')
    """
    with open("rulebook.txt", "r") as f:
        content = f.read()

    topic_lower = topic.lower()
    sections = content.split("## ")
    for section in sections:
        if topic_lower in section.lower():
            return f"📖 Rule Book — {section.strip()}"

    return f"📖 No rules found for '{topic}'."

player = {
    "name": "Adventurer",
    "hp": 20, "max_hp": 20,
    "strength": 3,
    "spell_slots": 3,
    "inventory": ["rusty sword", "leather armor", "10 gold coins"],
}

@tool
def get_player_state() -> str:
    """Get the current state of the player character including HP, inventory, and abilities."""
    return (
        f"🧙 {player['name']}\n"
        f"   HP: {player['hp']}/{player['max_hp']}\n"
        f"   Strength Modifier: +{player['strength']}\n"
        f"   Spell Slots: {player['spell_slots']}\n"
        f"   Inventory: {', '.join(player['inventory'])}"
    )

@tool
def update_player_state(
    hp_change: int = 0,
    add_item: str = "",
    remove_item: str = "",
    use_spell_slot: bool = False,
) -> str:
    """Update the player's state after an event.

    Args:
        hp_change: Amount to change HP by (positive for healing, negative for damage)
        add_item: An item to add to inventory
        remove_item: An item to remove from inventory
        use_spell_slot: Whether to consume a spell slot
    """
    changes = []

    if hp_change != 0:
        player["hp"] = max(0, min(player["max_hp"], player["hp"] + hp_change))
        direction = "healed" if hp_change > 0 else "took damage"
        changes.append(f"{direction} ({hp_change:+d} HP, now {player['hp']}/{player['max_hp']})")

    if add_item:
        player["inventory"].append(add_item)
        changes.append(f"gained '{add_item}'")

    if remove_item:
        if remove_item in player["inventory"]:
            player["inventory"].remove(remove_item)
            changes.append(f"lost '{remove_item}'")

    if use_spell_slot:
        if player["spell_slots"] > 0:
            player["spell_slots"] -= 1
            changes.append(f"used a spell slot ({player['spell_slots']} remaining)")
        else:
            changes.append("no spell slots remaining!")

    return f"📋 Updated: {', '.join(changes)}" if changes else "📋 No changes made."