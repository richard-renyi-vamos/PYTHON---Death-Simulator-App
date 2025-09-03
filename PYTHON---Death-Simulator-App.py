import random
import time

class Character:
    """
    Represents the character in the simulation.
    """
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.health = 100  # Health starts at 100
        self.is_alive = True

    def age_one_year(self):
        """
        Ages the character by one year and applies effects.
        """
        self.age += 1
        # Natural health decline with age, accelerates after 50
        if self.age > 50:
            self.health -= random.randint(1, 4)
        else:
            self.health -= 1
        
        # Check for death condition
        if self.health <= 0:
            self.health = 0
            self.is_alive = False
            print(f"** {self.name}'s health has faded. They have passed away. **")

    def apply_event_effect(self, health_change):
        """
        Applies the health change from an event.
        """
        self.health += health_change
        if self.health > 100:
            self.health = 100 # Health cannot exceed 100
        print(f"   (Health is now: {self.health})")

    def display_status(self):
        """
        Displays the character's current status.
        """
        print(f"--- Year {self.age} --- Health: {self.health}")


def run_simulation():
    """
    Main function to run the life simulation.
    """
    # Possible random events and their effect on health
    events = {
        "You started a new, successful business! The excitement invigorates you.": 5,
        "You caught a nasty flu.": -5,
        "You decided to start a regular hiking routine in nature.": 8,
        "A stressful period at work has taken its toll.": -7,
        "You've been eating very healthy lately.": 6,
        "You had a minor accident.": -10,
        "A wonderful vacation with your family leaves you feeling refreshed.": 10,
        "You neglected your health this year.": -6,
        "You discovered a passion for a new hobby.": 4
    }

    character_name = input("Enter your character's name: ")
    player = Character(name=character_name, age=18)
    print(f"\nSimulation begins for {player.name} at age {player.age}.")
    
    # Main simulation loop
    while player.is_alive:
        player.display_status()
        player.age_one_year()

        # There's a 40% chance of a random event happening each year
        if random.random() < 0.4 and player.is_alive:
            event_description, health_effect = random.choice(list(events.items()))
            print(f"-> Event: {event_description}")
            player.apply_event_effect(health_effect)

        # End simulation at a very old age regardless of health
        if player.age > 110 and player.is_alive:
            print(f"** After a long and full life, {player.name} passes away peacefully at age {player.age}. **")
            player.is_alive = False

        time.sleep(0.5) # Pause for half a second to make it readable

    print(f"\n--- Simulation Over ---")
    print(f"{player.name}'s life lasted {player.age} years.")

# Start the simulation
if __name__ == "__main__":
    run_simulation()
