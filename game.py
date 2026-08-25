import random
import json
from typing import Dict, List, Tuple

class Islander:
    def __init__(self, name: str, personality: str, job: str, likes: List[str]):
        self.name = name
        self.personality = personality
        self.job = job
        self.likes = likes
        self.relationship = 0  # -100 to 100
        self.coupled = False
        self.couple_with = None

    def __repr__(self):
        return f"{self.name} ({self.personality})"

class LoveIslandGame:
    def __init__(self):
        self.player = None
        self.islanders = []
        self.day = 1
        self.money = 5000
        self.relationship_statuses = {}
        self.elimination_votes = {}
        self.initialize_game()

    def initialize_game(self):
        """Initialize the game with islanders and player"""
        islanders_data = [
            Islander("Alex", "charming", "model", ["fashion", "fitness", "humor"]),
            Islander("Jordan", "intelligent", "lawyer", ["books", "politics", "travel"]),
            Islander("Casey", "adventurous", "pilot", ["sports", "music", "nature"]),
            Islander("Riley", "creative", "artist", ["art", "music", "coffee"]),
            Islander("Morgan", "athletic", "trainer", ["fitness", "sports", "health"]),
            Islander("Taylor", "witty", "comedian", ["humor", "movies", "nightlife"]),
        ]
        self.islanders = islanders_data
        for islander in self.islanders:
            self.relationship_statuses[islander.name] = 0

    def display_title(self):
        """Display game title"""
        print("\n" + "="*60)
        print("          🏝️  LOVE ISLAND: TEXT EDITION  🏝️")
        print("="*60 + "\n")

    def create_player(self):
        """Create the player character"""
        print("Welcome to Love Island!")
        print("\nLet's create your character...\n")
        
        name = input("What's your name? ").strip()
        
        print("\nChoose your personality:")
        personalities = ["charming", "intelligent", "adventurous", "creative", "athletic", "witty"]
        for i, p in enumerate(personalities, 1):
            print(f"{i}. {p}")
        
        choice = int(input("\nSelect (1-6): ")) - 1
        personality = personalities[choice]
        
        print("\nChoose your job:")
        jobs = ["model", "lawyer", "pilot", "artist", "trainer", "comedian"]
        for i, j in enumerate(jobs, 1):
            print(f"{i}. {j}")
        
        choice = int(input("\nSelect (1-6): ")) - 1
        job = jobs[choice]
        
        self.player = Islander(name, personality, job, [])
        print(f"\n✨ Welcome to Love Island, {name}! ✨\n")

    def show_islanders(self):
        """Display all islanders with relationship status"""
        print("\n" + "="*60)
        print("            📋 AVAILABLE ISLANDERS")
        print("="*60)
        for i, islander in enumerate(self.islanders, 1):
            rel_status = self.relationship_statuses[islander.name]
            status_emoji = "💕" if rel_status > 50 else "😐" if rel_status > 0 else "😒"
            print(f"\n{i}. {islander.name}")
            print(f"   Job: {islander.job}")
            print(f"   Personality: {islander.personality}")
            print(f"   Likes: {', '.join(islander.likes)}")
            print(f"   Relationship: {rel_status}/100 {status_emoji}")

    def day_activity(self) -> str:
        """Simulate a day activity"""
        activities = [
            "Beach Volleyball",
            "Pool Party",
            "Cooking Challenge",
            "Movie Night",
            "Spa Day",
            "Truth or Dare",
            "Cocktail Party",
            "Gym Session"
        ]
        return random.choice(activities)

    def interact_with_islander(self, islander: Islander) -> bool:
        """Interact with an islander"""
        print(f"\n{'='*60}")
        print(f"💬 Talking to {islander.name}")
        print(f"{'='*60}")
        print(f"\nWhat do you want to discuss?")
        print("1. Their job and interests")
        print("2. Compliment their appearance")
        print("3. Ask about their dreams")
        print("4. Tell a joke")
        print("5. Back away")
        
        choice = input("\nChoose (1-5): ").strip()
        
        if choice == "5":
            return False
        
        # Calculate relationship change based on personality match
        compatibility_boost = 0
        if choice == "1" and "intelligence" in islander.likes or islander.personality == "intelligent":
            compatibility_boost = 15
        elif choice == "2":
            compatibility_boost = 10
        elif choice == "3":
            compatibility_boost = 12
        elif choice == "4" and islander.personality == "witty":
            compatibility_boost = 18
        else:
            compatibility_boost = 5
        
        # Random component
        compatibility_boost += random.randint(-5, 10)
        
        self.relationship_statuses[islander.name] += compatibility_boost
        self.relationship_statuses[islander.name] = min(100, max(-100, self.relationship_statuses[islander.name]))
        
        responses = {
            "1": f"That's interesting! I love talking about my passions.",
            "2": f"Aww, thanks! You're pretty cute yourself 😊",
            "3": f"I want to find real love here and build something special.",
            "4": f"Haha, that's funny! I like your sense of humor."
        }
        
        print(f"\n{islander.name}: {responses.get(choice, 'Thanks for chatting!')}")
        print(f"\n💕 Relationship increased by {compatibility_boost}!")
        print(f"   Current relationship: {self.relationship_statuses[islander.name]}/100")
        
        return True

    def recoupling_ceremony(self):
        """Hold a recoupling ceremony"""
        print(f"\n{'='*60}")
        print("🌹 RECOUPLING CEREMONY 🌹")
        print(f"{'='*60}")
        print(f"\nIt's time to couple up!")
        print(f"\nChoose someone you'd like to couple with:")
        
        available = [i for i in self.islanders if i.name != self.player.name]
        for i, islander in enumerate(available, 1):
            rel = self.relationship_statuses[islander.name]
            print(f"{i}. {islander.name} (Relationship: {rel}/100)")
        
        choice = int(input(f"\nChoose (1-{len(available)}): ")) - 1
        chosen = available[choice]
        
        print(f"\n✨ You've chosen {chosen.name}!")
        
        if self.relationship_statuses[chosen.name] > 30:
            print(f"{chosen.name}: Yes! I'd love to couple up with you! 💕")
            self.player.coupled = True
            self.player.couple_with = chosen.name
            self.money += 500
            print(f"\n💰 +500 money for successful coupling!")
        else:
            print(f"{chosen.name}: I... I appreciate it, but I need more time...")
            print(f"❌ Coupling rejected. Try building your relationship more.")

    def elimination_round(self):
        """Handle elimination voting"""
        print(f"\n{'='*60}")
        print("🔥 ELIMINATION ROUND 🔥")
        print(f"{'='*60}")
        print(f"\nTime to vote someone out!")
        print(f"\nWho would you like to send home?")
        
        for i, islander in enumerate(self.islanders, 1):
            if islander.name != self.player.name:
                print(f"{i}. {islander.name}")
        
        choice = int(input(f"\nChoose (1-{len(self.islanders)-1}): ")) - 1
        eliminated = self.islanders[choice]
        
        print(f"\n👋 {eliminated.name} has been eliminated from Love Island!")
        self.islanders.remove(eliminated)
        del self.relationship_statuses[eliminated.name]

    def play_day(self):
        """Simulate one day of the game"""
        print(f"\n{'='*60}")
        print(f"☀️  DAY {self.day}")
        print(f"{'='*60}")
        print(f"\nMoney: 💰 {self.money}")
        
        activity = self.day_activity()
        print(f"\nToday's activity: {activity}")
        
        print(f"\nWhat would you like to do?")
        print("1. Interact with someone")
        print("2. Rest and relax")
        print("3. View islanders")
        print("4. Check status")
        
        choice = input("\nChoose (1-4): ").strip()
        
        if choice == "1":
            self.show_islanders()
            islander_choice = int(input(f"\nWho do you want to talk to? (1-{len(self.islanders)}): ")) - 1
            if 0 <= islander_choice < len(self.islanders):
                self.interact_with_islander(self.islanders[islander_choice])
        elif choice == "2":
            print("\nYou relax by the pool...")
            self.money += 100
            print("Gained 100 money from sponsorship!")
        elif choice == "3":
            self.show_islanders()
        elif choice == "4":
            self.show_status()

    def show_status(self):
        """Show player status"""
        print(f"\n{'='*60}")
        print("📊 YOUR STATUS")
        print(f"{'='*60}")
        print(f"Name: {self.player.name}")
        print(f"Job: {self.player.job}")
        print(f"Personality: {self.player.personality}")
        print(f"Money: 💰 {self.money}")
        print(f"Coupled: {'Yes' if self.player.coupled else 'No'}")
        if self.player.coupled:
            print(f"Coupled with: {self.player.couple_with}")

    def play_game(self):
        """Main game loop"""
        self.display_title()
        self.create_player()
        
        game_days = 10
        
        while self.day <= game_days:
            self.play_day()
            
            if self.day % 3 == 0 and self.day < game_days:
                input("\nPress Enter to continue to the next event...")
                self.recoupling_ceremony()
            
            if self.day % 4 == 0 and self.day < game_days:
                input("\nPress Enter to continue...")
                self.elimination_round()
            
            self.day += 1
            input("\nPress Enter to move to the next day...")
        
        self.show_finale()

    def show_finale(self):
        """Show game finale"""
        print(f"\n{'='*60}")
        print("🏆 LOVE ISLAND FINALE 🏆")
        print(f"{'='*60}")
        
        best_relationship = max(self.relationship_statuses.items(), key=lambda x: x[1])
        
        print(f"\nCongratulations, {self.player.name}!")
        print(f"\nYour strongest connection was with: {best_relationship[0]}")
        print(f"Relationship Level: {best_relationship[1]}/100")
        print(f"Final Money: 💰 {self.money}")
        
        if best_relationship[1] > 70:
            print(f"\n🌟 Amazing! {best_relationship[0]} is ready to take things further!")
            print("YOU WIN! 🎉")
        elif best_relationship[1] > 40:
            print(f"\n💫 You made a real connection with {best_relationship[0]}.")
            print("Good job! Play again to find your perfect match.")
        else:
            print(f"\nLove Island wasn't your thing this time.")
            print("Try again and focus on building stronger connections!")

if __name__ == "__main__":
    game = LoveIslandGame()
    game.play_game()
