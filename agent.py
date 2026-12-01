import random
from strands import Agent, tool
from strands.models.ollama import OllamaModel
from rulebook import lookup_rule, get_player_state, update_player_state

@tool
def roll_dice(sides: int, count: int = 1) -> str:
    """Roll dice and return the results.

    Args:
        sides: Number of sides on each die (e.g. 6 for a standard die, 20 for a d20)
        count: How many dice to roll
    """
    rolls = [random.randint(1, sides) for _ in range(count)]
    total = sum(rolls)
    if count == 1:
        return f"🎲 Rolled a d{sides}: {rolls[0]}"
    return f"🎲 Rolled {count}d{sides}: {rolls} (Total: {total})"

model = OllamaModel(host="http://localhost:11434", model_id="llama3.1")

agent = Agent(
    model = model,
    system_prompt="""You are a dramatic and entertaining tabletop RPG games master.

Your responsibilities:
- Narrate scenes vividly and with atmosphere
- Use dice rolls to determine the outcomes of actions involving chance
- Consult the rule book when you need to know game mechanics
- Track the player's state (HP, inventory, spell slots) and update it after events
- Always check the player's current state before making decisions about their abilities

Game rules:
- A d20 roll of 15+ is generally a success for skill checks
- Always look up specific rules in the rule book rather than making them up
- Apply damage and healing by updating the player's state
- Be fair but dramatic. Make every roll feel consequential""",
    tools=[roll_dice, lookup_rule, get_player_state, update_player_state],
)

#agent("I kick open the tavern door and stride up to the bar. 'Barkeep! Your finest ale!'")
agent("Set the scene. I'm a wandering adventurer arriving at a small village at dusk.")

while True:
    user_input = input(" ")
    if user_input.lower() in ("quit", "exit"):
        print("Thanks for playing!")
        break
    agent(user_input)