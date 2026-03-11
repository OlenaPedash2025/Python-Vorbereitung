import datetime

from DiceGame import DiceGame
from GameSession import GameSession
from InputHandler import InputHandler
from SaveFile import SaveFile


if __name__ == "__main__":
    
    current_sides = 6
    engine = DiceGame(sides=current_sides)
    session = GameSession(sides=current_sides)
    saver = SaveFile(".json") 
    
    print("Welcome to the Dice Game!")
    
    while True:
        choice = InputHandler.get_user_choice()
        
        if choice == 'r':
            result = engine.roll()
            session.add_result(result)
            print(f"\n Result: {result}")
            
        elif choice == 's':
            print(f"\n" + "="*25)
            print(f" CURRENT SESSION")
            print(f"Sides: {session.sides}")
            print(f"Total Rolls: {session.total_rolls}")
            print(f"Average: {session.average_roll:.2f}")
            print(f"Distribution: {session.statistics}")
            print("="*25)
            
        elif choice == 'o':
            file_path = saver.show_menu()
            if file_path:
                data = saver.load_game(file_path)
                if data:
                    current_sides = data.get("sides", 6)
                    engine = DiceGame(sides=current_sides)
                    session = GameSession(sides=current_sides)
                    session.history = data.get("history", [])
                    print(f"\n Loaded history from {file_path.name}")

        elif choice == 'q':
            game_data = {
                "sides": session.sides,
                "history": session.history,
                "timestamp": str(datetime.datetime.now())
            }
            saver.save_game(game_data)
            print("Progress saved. Goodbye!")
            break
            
        elif choice == 'e':
            confirm = input("Exit without saving? (y/n): ").lower()
            if confirm == 'y':
                print("Goodbye!")
                break