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
        # Increased the range slightly to reflect aging's variability
        if self.age > 50:
            self.health -= random.randint(1, 5)
        else:
            self.health -= random.randint(0, 2) # Health might stay the same when young
        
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
        if self.health < 0: # Ensure health doesn't drop below zero from a major negative event
             self.health = 0
             if self.is_alive: # Only check for sudden death if still alive
                 self.is_alive = False
                 print(f"   (Health dropped to {self.health})")
                 print(f"** {self.name}'s life was tragically cut short by a sudden event! **")
        print(f"   (Health is now: {self.health})")

    def display_status(self):
        """
        Displays the character's current status.
        """
        print(f"--- Year {self.age} --- Health: {self.health}")


def major_life_event(character):
    """
    Triggers a less frequent, high-impact life event for the character.
    These events are often related to the user's stated interests (spirituality, business, health, family/nature).
    """
    major_events = {
        "You founded a major company that became incredibly successful!": 15, # Business
        "You suffered a significant financial loss and burnout.": -20, # Business/Health
        "You had a profound spiritual awakening that brought deep inner peace.": 12, # Spirituality
        "A close family member became seriously ill, causing great stress.": -15, # Family
        "You embarked on a multi-year journey studying nature and traditional health practices.": 20, # Nature/Health
        "You went through a difficult divorce or loss.": -25 # Family
    }
    
    event_description, health_effect = random.choice(list(major_events.items()))
    print(f"\n*** MAJOR LIFE EVENT! ***")
    print(f"-> {event_description}")
    character.apply_event_effect(health_effect)
    print(f"*** END OF MAJOR EVENT ***\n")

def display_life_summary(character):
    """
    Prints a narrative summary of the character's life based on their lifespan.
    """
    lifespan = character.age
    print("\n" + "="*40)
    print(f"| {character.name}'s LIFE SUMMARY |")
    print("="*40)
    print(f"{character.name} lived a total of **{lifespan} years**.")
    
    if lifespan < 50:
        print("Their life was regrettably brief, perhaps cut short by misfortune or poor health habits.")
    elif lifespan < 80:
        print("They enjoyed a respectable, full life, experiencing many of the world's joys and struggles.")
    else:
        print("They were truly blessed with longevity, living a long, rich, and storied life.")
    print("May their legacy continue.")
    print("="*40)


def run_simulation():
    """
    Main function to run the life simulation.
    """
    # Possible random minor events and their effect on health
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
    print(f"\nSimulation begins for **{player.name}** at age {player.age}.")
    
    # Main simulation loop
    while player.is_alive:
        player.display_status()
        
        # Chance for a MAJOR life event (occurs about every 10 years on average)
        if random.random() < 0.1 and player.is_alive:
            major_life_event(player)

        # There's a 40% chance of a MINOR random event happening each year
        if random.random() < 0.4 and player.is_alive:
            event_description, health_effect = random.choice(list(events.items()))
            print(f"-> Event: {event_description}")
            player.apply_event_effect(health_effect)

        # Must age the character *after* events to allow events to affect the current year
        player.age_one_year() 
        
        # End simulation at a very old age regardless of health
        if player.age > 100 and player.is_alive and random.random() < 0.15: # 15% annual chance after 100
             print(f"** After a long and full life, {player.name} passes away peacefully at age {player.age}. **")
             player.is_alive = False
        elif player.age > 120 and player.is_alive: # Hard stop at 120
             print(f"** {player.name} reached the incredible age of 120 and passes away peacefully. **")
             player.is_alive = False

        time.sleep(0.5) # Pause for half a second to make it readable

    # Call the new function to display the end-of-life summary
    display_life_summary(player)

# Start the simulation
if __name__ == "__main__":
    run_simulation()
