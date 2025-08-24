import requests
import random

URL = "https://bored-api.appbrewery.com"

# Function 1: Get Random Activity
# Get a completely random activity suggestion
def get_random_activity():
    try:
        response = requests.get(f"{URL}/random", timeout=5)
        response.raise_for_status()
        data = response.json()
        print(f"\nActivity: {data['activity']}")
        print(f"Type: {data['type']}\n")
    except requests.exceptions.RequestException as e:
        print(f"Error fetching activity: {e}")

# Function 2: Get Activity by Type
# Get an activity based on type (education, recreational, social, diy, charity, cooking, relaxation, music, busywork).
def get_activity_by_type():
    activity_type = input("\nEnter activity type (e.g., education, recreational, social, diy): ").strip().lower()
    try:
        response = requests.get(f"{URL}/filter", params={"type": activity_type}, timeout=5)
        response.raise_for_status()
        data = response.json()
        if isinstance(data, list) and len(data) > 0:
            activity = random.choice(data)
            print(f"\nActivity: {activity['activity']}")
            print(f"Type: {activity['type']}\n")
        else:
            print("No activity found for that type.\n")
    except requests.exceptions.RequestException as e:
        print(f"Error fetching activity: {e}")

# Function 3: Get Activity by Participants
# Get an activity suggestion based on number of participants.
def get_activity_by_participants():
    try:
        participants = int(input("\nEnter number of participants: ").strip())
        response = requests.get(f"{URL}/filter", params={"participants": participants}, timeout=5)
        response.raise_for_status()
        data = response.json()
        if isinstance(data, list) and len(data) > 0:
            activity = random.choice(data)
            print(f"\nActivity: {activity['activity']}")
            print(f"Type: {activity['type']}")
            print(f"Participants: {activity['participants']}\n")
        else:
            print("No activity found for that number of participants.\n")
    except ValueError:
        print("Please enter a valid number.\n")
    except requests.exceptions.RequestException as e:
        print(f"Error fetching activity: {e}")

# ==========================================================================================================================
# ==========================================================================================================================

# Main menu and main function
# Display the main menu
def show_menu():
    print("\nBored Activity Finder")
    print("=" * 21)
    print("1. Get a random activity")
    print("2. Get activity by type")
    print("3. Get activity by participants")
    print("4. Exit")

# Main function with menu loop
def main():
    print("Welcome to the Bored Activity Finder!")
    
    while True:
        show_menu()
        
        try:
            choice = input("\nChoose an option (1-4): ")
            
            if choice == '1':
                get_random_activity()
            elif choice == '2':
                get_activity_by_type()
            elif choice == '3':
                get_activity_by_participants()
            elif choice == '4':
                print("Thanks for using Bored Activity Finder!")
                break
            else:
                print("Invalid choice! Please choose 1-4.")
                
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break

if __name__ == "__main__":
    main()