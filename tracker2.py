
# name- shalini
# Date: 6 October, 2025
# Project Title: Building a Calorie Tracking Console App

import datetime

def daily_calorie_tracker():
    """
    A command-line tool to track daily calorie intake, compare it against a limit,
    and save the session log to a file.
    """
    # Task 1: Setup & Introduction
    print("---------------------------------------------")
    print("        Welcome to the Daily Calorie Tracker!        ")
    print("---------------------------------------------")
    print("This tool helps you log your meals, track total calories,")
    print("and compare your intake against a daily limit.")
    print()

    # Task 2: Input & Data Collection
    meal_names = []
    calorie_amounts = []
    
    while True:
        try:
            num_meals = int(input("How many meals would you like to log? "))
            if num_meals > 0:
                break
            else:
                print("Please enter a positive number.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")

    for i in range(num_meals):
        meal_name = input(f"Enter the name for meal #{i + 1}: ")
        
        while True:
            try:
                # Convert calorie amount to float for flexibility
                calories = float(input(f"Enter the calories for {meal_name}: "))
                if calories >= 0:
                    break
                else:
                    print("Calories must be a positive number.")
            except ValueError:
                print("Invalid input. Please enter a valid number for calories.")
        
        meal_names.append(meal_name)
        calorie_amounts.append(calories)

    # Task 3: Calorie Calculations
    total_calories = sum(calorie_amounts)
    average_calories = total_calories / num_meals if num_meals > 0 else 0

    while True:
        try:
            daily_limit = float(input("\nEnter your daily calorie limit: "))
            if daily_limit > 0:
                break
            else:
                print("Your daily limit must be a positive number.")
        except ValueError:
            print("Invalid input. Please enter a valid number for the limit.")

    # Task 4: Exceed Limit Warning System
    limit_status_message = ""
    if total_calories > daily_limit:
        limit_status_message = f"Warning: You have exceeded your daily limit of {daily_limit:.2f} calories by {total_calories - daily_limit:.2f} calories."
    else:
        remaining = daily_limit - total_calories
        limit_status_message = f"Success! You are within your daily limit. You have {remaining:.2f} calories remaining."

    # Task 5: Neatly Formatted Output
    # Building the summary string to be used for both printing and file saving
    summary = "\n--- Your Calorie Summary ---\n"
    summary += f"{'Meal Name':<20}{'Calories':>10}\n"
    summary += "--------------------------------\n"
    for i in range(len(meal_names)):
        summary += f"{meal_names[i]:<20}{calorie_amounts[i]:>10.2f}\n"
    summary += "--------------------------------\n"
    summary += f"{'Total:':<20}{total_calories:>10.2f}\n"
    summary += f"{'Average:':<20}{average_calories:>10.2f}\n\n"
    summary += f"Daily Limit: {daily_limit:.2f}\n"
    summary += f"Status: {limit_status_message}\n"
    
    print(summary)

    # Task 6 (Bonus): Save Session Log to File
    save_log = input("Would you like to save this session log to a file? (yes/no): ").strip().lower()

    if save_log in ['yes', 'y']:
        try:
            # Get current timestamp
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            # Using "w" to write to a new file for each session as per instructions.
            # For a continuous log, "a" (append mode) would be used.
            with open("calorie_log.txt", "w") as file:
                file.write(f"Session Log saved on: {timestamp}\n")
                file.write(summary)
            print("Successfully saved the log to calorie_log.txt")
        except IOError as e:
            print(f"Error: Could not write to file. {e}")
    else:
        print("Log not saved. Have a great day!")


# Run the main function when the script is executed
if __name__ == "__main__":
    daily_calorie_tracker()