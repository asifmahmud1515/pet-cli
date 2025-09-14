import time
import os
import random
import json
from pathlib import Path
from rich.console import Console

console = Console()
SAVE_FILE = Path.home() / ".cli-pet" / "pet.json"

# ===============================
# Smooth Cat Animation Frames
# ===============================
cat_frames = {
    "happy": [
r"""
 /\_/\  
( ^.^ ) 
 > ^ <  Meow!
""",
r"""
 /\_/\  
( ^o^ ) 
 > ^ <  Purring!
""",
r"""
 /\_/\  
( ^.^ ) 
  > ^ <  Tail wag!
""",
r"""
 /\_/\  
( ^o^ ) 
  > ^ <  Wiggle!
"""
    ],
    "neutral": [
r"""
 /\_/\  
( -.- ) 
 > ^ <  ...
""",
r"""
 /\_/\  
( o_o ) 
 > ^ <  ...
"""
    ],
    "sad": [
r"""
 /\_/\  
( ;_; ) 
 > ^ <  Sigh...
""",
r"""
 /\_/\  
( T_T ) 
 > ^ <  ...
""",
r"""
 /\_/\  
( ;_; ) 
  > ^ <  Cry...
"""
    ],
    "dead": [
r"""
 /\_/\  
( x_x ) 
 > ^ <  RIP
"""
    ]
}

def animate_cat(mood, duration=1.5, delay=0.2):
    """Animate cat for a short duration based on mood"""
    frames = cat_frames.get(mood, cat_frames["neutral"])
    end_time = time.time() + duration
    while time.time() < end_time:
        for frame in frames:
            console.clear()
            console.print(frame, style="magenta")
            time.sleep(delay)

# ===============================
# Pet Class
# ===============================
class Pet:
    def __init__(self, name, hunger=50, happiness=50, energy=50, alive=True):
        self.name = name
        self.hunger = hunger
        self.happiness = happiness
        self.energy = energy
        self.alive = alive

    def mood(self):
        if not self.alive:
            return "dead"
        if self.hunger < 20 or self.energy < 20:
            return "sad"
        if self.happiness > 60:
            return "happy"
        return "neutral"

    def status(self):
        mood = self.mood()
        animate_cat(mood, duration=1.2, delay=0.2)
        console.print(f"[bold cyan]--- {self.name}'s Status ---[/bold cyan]")
        console.print(f"Hunger: [yellow]{self.hunger}[/yellow]")
        console.print(f"Happiness: [magenta]{self.happiness}[/magenta]")
        console.print(f"Energy: [green]{self.energy}[/green]")
        console.print(f"Mood: {mood.capitalize()}")

    def feed(self):
        self.hunger = min(100, self.hunger + 20)
        console.print(f"[yellow]{self.name} enjoyed the meal![/yellow]")

    def play(self):
        if self.energy > 10:
            self.happiness = min(100, self.happiness + 15)
            self.energy -= 10
            console.print(f"[magenta]{self.name} had fun playing![/magenta]")
        else:
            console.print(f"[red]{self.name} is too tired to play![/red]")

    def rest(self):
        self.energy = min(100, self.energy + 25)
        self.hunger -= 10
        console.print(f"[green]{self.name} is resting...[/green]")

    def tick(self):
        self.hunger -= 5
        self.happiness -= 3
        self.energy -= 2

        if random.random() < 0.1:
            console.print(f"[red]Oh no! {self.name} feels sick![/red]")
            self.happiness -= 10

        if self.hunger <= 0 or self.energy <= 0:
            self.alive = False
            console.print(f"\n💀 [bold red]{self.name} has passed away...[/bold red]")

    def to_dict(self):
        return {
            "name": self.name,
            "hunger": self.hunger,
            "happiness": self.happiness,
            "energy": self.energy,
            "alive": self.alive
        }

    @staticmethod
    def from_dict(data):
        return Pet(
            name=data["name"],
            hunger=data["hunger"],
            happiness=data["happiness"],
            energy=data["energy"],
            alive=data["alive"]
        )

# ===============================
# Save/Load Functions
# ===============================
def clear():
    os.system("cls" if os.name == "nt" else "clear")

def save_pet(pet):
    SAVE_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(SAVE_FILE, "w") as f:
        json.dump(pet.to_dict(), f)

def load_pet():
    if SAVE_FILE.exists():
        with open(SAVE_FILE, "r") as f:
            data = json.load(f)
            return Pet.from_dict(data)
    return None

# ===============================
# Game Loop
# ===============================
def game():
    console.print("[bold cyan]Welcome to Terminal Pet![/bold cyan]")

    pet = load_pet()
    if pet:
        console.print(f"[green]Loaded your pet {pet.name} from last session![/green]")
        if not pet.alive:
            console.print("[red]Your previous pet died. Let's create a new one![/red]")
            name = input("Name your new pet: ")
            pet = Pet(name)
    else:
        name = input("Name your pet: ")
        pet = Pet(name)

    while pet.alive:
        clear()
        pet.status()
        console.print("\n[bold]Choose an action:[/bold]")
        console.print("1. Feed 🍖")
        console.print("2. Play 🎮")
        console.print("3. Rest 💤")
        console.print("4. Quit")

        choice = input("> ")
        if choice == "1":
            pet.feed()
        elif choice == "2":
            pet.play()
        elif choice == "3":
            pet.rest()
        elif choice == "4":
            save_pet(pet)
            break

        pet.tick()
        save_pet(pet)
        time.sleep(0.5)

if __name__ == "__main__":
    game()

