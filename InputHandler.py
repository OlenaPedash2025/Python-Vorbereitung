
class InputHandler:
    @staticmethod
    def get_user_choice() -> str:
        valid_choices = ['r', 'e', 'q', 'o', 's']
        while True:
            print("\n" + "-"*30)
            print("[R] Roll Dice")
            print("[S] Show Statistics")
            print("[O] Open / Load Game")
            print("[Q] Save and Quit")
            print("[E] Exit without saving")
            choice = input("Choose an option: ").strip().lower()

            if choice in valid_choices:
                return choice
            print("\n Invalid choice. Please try again.")