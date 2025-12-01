"""
Assignment: Pokemon Battle Simulator

Your job is to implement a simple Pokemon class with the following features:
- Each Pokemon has a name, type, health points (HP), and attack power.
- Implement methods for attacking another Pokemon, taking damage, and checking if the Pokemon has fainted.
- Create a simple battle simulation between two Pokemon using the implemented class.

PREREQUISITES:
in your terminal, run:
"pip install rich pyfiglet"

this will install the necessary libraries for some extra styling in the console :)

YOU ONLY HAVE TO MODIFY THE POKEMON CLASS! 
All other code is provided for you :)

This is gonna be cool

Good luck!
"""

# extra styling imports for cool points lol
import time
from pyfiglet import figlet_format
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

# Initialize the Rich Console
console = Console()

class Pokemon:
    """Create this class
    You'll need:
    - __init__ method -> initialize name, type, hp, and attack power
    - attack method -> used attack another Pokemon
    - take_damage -> method to reduce HP
    - is_fainted -> method to check if HP <= 0
    """
    def __init__(self, name, p_type, hp, attack_power):
        """Initialize the Pokemon with name, type, hp, and attack power."""
        self.name = name
        self.p_type = p_type
        self.hp = hp
        self.attack_power = attack_power
        pass

    def attack(self, other):
        """
        Attack another Pokemon and reduce its HP. 
        Please add some print statments for feedback
        
        ex. "Pikachu attacks Bulbasaur for 10 damage!"
        """
        print(f"{self.name} attacks {other.name} for {self.attack_power} damage!")
        other.take_damage(self.attack_power)
        pass

    def take_damage(self, damage):
        """Reduce HP by damage taken. Should also check if the Pokemon has fainted.
        Please add some print statments for feedback
        
        ex. "Bulbasaur takes 10 damage! Remaining HP: 30"
        """
        self.hp -= damage
        if self.hp < 0:
            self.hp = 0
        print(f"{self.name} takes {damage} damage! Remaining HP: {self.hp}")
        pass

    def is_fainted(self):
        """Check if the Pokemon has fainted."""
        return self.hp <= 0
        pass
    

# === BATTLE SIMULATION ===
def print_hp_bar(pokemon, starting_hp):
    """Print a stylized HP bar using Rich colors."""
    hp_ratio = pokemon.hp / starting_hp
    bar_length = int(hp_ratio * 20) # Increased length for better visibility
    
    # Determine Color based on HP
    if hp_ratio > 0.5:
        color = "green"
    elif hp_ratio > 0.2:
        color = "yellow"
    else:
        color = "red"

    # Create the bar string
    filled = "█" * bar_length
    empty = "░" * (20 - bar_length)
    
    # Format the output string
    # [bold white]Name[/]  [color]████░░[/]  (HP/Total)
    console.print(
        f"[bold white]{pokemon.name}:[/] "
        f"[{color}]{filled}{empty}[/] "
        f"({pokemon.hp}/{starting_hp})"
    )

def battle(pokemon1, pokemon2):
    """Simulate a battle between two Pokemon with stylized output."""
    
    # 1. LARGE TEXT for Battle Start
    title = figlet_format(f"BATTLE !", font="slant")
    console.print(f"[bold cyan]{title}[/]")
    console.print(f"[bold yellow] >>> {pokemon1.name} VS {pokemon2.name} <<< [/]\n", justify="center")
    
    starting_hp1 = pokemon1.hp
    starting_hp2 = pokemon2.hp
    turn = 0
    
    while not pokemon1.is_fainted() and not pokemon2.is_fainted():
        attacking_pokemon = pokemon1 if turn % 2 == 0 else pokemon2
        
        # 2. STYLED PANEL for the Turn Header
        console.print(Panel(f"TURN {turn+1}: {attacking_pokemon.name}'s Move", style="bold purple", expand=False))
        
        # Print HP Bars
        print_hp_bar(pokemon1, starting_hp1)
        print_hp_bar(pokemon2, starting_hp2)
        print() # Empty line for spacing

        # Slight delay to make it feel like a real battle
        time.sleep(1) 

        if turn % 2 == 0:
            pokemon1.attack(pokemon2)
            console.print(f" > [cyan]{pokemon1.name}[/] attacks [orange1]{pokemon2.name}[/]!")
        else:
            pokemon2.attack(pokemon1)
            console.print(f" > [orange1]{pokemon2.name}[/] attacks [cyan]{pokemon1.name}[/]!")
            
        turn += 1
        time.sleep(0.5)

    winner = pokemon1 if not pokemon1.is_fainted() else pokemon2
    
    # 3. LARGE TEXT for the Winner
    winner_text = figlet_format(f"{winner.name} Wins!", font="starwars")
    console.print(f"[bold green]{winner_text}[/]")


# === RUN BATTLE SIMULATION ===

# feel free to change the Pokemon stats for testing and for fun :)

pikachu = Pokemon("Pikachu", "Electric", 50, 15) # create a pikachu
bulbasaur = Pokemon("Bulbasaur", "Grass", 60, 10) # create a bulbasaur
battle(pikachu, bulbasaur) # start the battle simulation :O

