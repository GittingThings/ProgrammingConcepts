#Prompt logic for the main logic player moves

def get_choice(prompt):
    return input(prompt).lower().strip()


def show_actions():
    print("\nActions: look, move, use, inventory, stats, quit")