def test_exercise(exercise_num: int) -> None:
    """Import and run the requested exercise function."""
    try:
        if exercise_num == 0:
            from ft_hello_garden import ft_hello_garden
            print("--- Exercise 0: Hello Garden ---")
            ft_hello_garden()

        elif exercise_num == 1:
            from ft_garden_name import ft_garden_name
            print("--- Exercise 1: Garden Name ---")
            ft_garden_name()

        elif exercise_num == 2:
            from ft_plot_area import ft_plot_area
            print("--- Exercise 2: Garden Plot Area ---")
            ft_plot_area()

        elif exercise_num == 3:
            from ft_harvest_total import ft_harvest_total
            print("--- Exercise 3: Harvest Total ---")
            ft_harvest_total()

        elif exercise_num == 4:
            from ft_plant_age import ft_plant_age
            print("--- Exercise 4: Plant Age Check ---")
            ft_plant_age()

        elif exercise_num == 5:
            from ft_water_reminder import ft_water_reminder
            print("--- Exercise 5: Water Reminder ---")
            ft_water_reminder()

        elif exercise_num == 6:
            from ft_count_harvest_iterative import ft_count_harvest_iterative
            from ft_count_harvest_recursive import ft_count_harvest_recursive
            print("--- Exercise 6: Count to Harvest (Iterative) ---")
            ft_count_harvest_iterative()
            print("--- Exercise 6: Count to Harvest (Recursive) ---")
            ft_count_harvest_recursive()

        elif exercise_num == 7:
            from ft_seed_inventory import ft_seed_inventory
            print("--- Exercise 7: Seed Inventory ---")
            ft_seed_inventory("tomato", 15, "packets")
            ft_seed_inventory("carrot", 8, "grams")
            ft_seed_inventory("lettuce", 12, "area")
            ft_seed_inventory("basil", 5, "boxes")

        else:
            print("Invalid exercise number. Choose between 0 and 7.")

    except ImportError as error:
        print(f"[Error] Missing file or wrong function name: {error}")
    except Exception as error:
        print(f"[Error] Something went wrong during execution: {error}")


def main() -> None:
    print("Welcome to Growing Code Tester!")
    print("0-7: Test a specific exercise | a: Test all exercises")
    choice = input("Which exercise do you want to test? ").strip().lower()

    if choice == "a":
        for i in range(8):
            print()
            test_exercise(i)
    elif choice.isdigit() and 0 <= int(choice) <= 7:
        print()
        test_exercise(int(choice))
    else:
        print("Invalid choice. Please enter a number from 0 to 7, or 'a'.")


if __name__ == "__main__":
    main()