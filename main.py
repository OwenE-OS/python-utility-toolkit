from password_generator import generate_password
from file_organiser import organise_files
from system_info import show_system_info
from text_analyser import analyse_text
from ip_information import analyse_ip

def main():
    actions = {"1": generate_password, "2": organise_files, "3": show_system_info,
               "4": analyse_text, "5": analyse_ip}
    while True:
        print("\n" + "=" * 46)
        print("          PYTHON UTILITY TOOLKIT")
        print("=" * 46)
        print("1. Password generator\n2. File organiser\n3. System information")
        print("4. Text analyser\n5. IP address analyser\n0. Exit")
        choice = input("\nSelect an option: ").strip()
        if choice == "0":
            print("Thanks for using Python Utility Toolkit.")
            break
        action = actions.get(choice)
        if action is None:
            print("Invalid choice.")
            continue
        try:
            action()
        except (OSError, ValueError) as error:
            print(f"Operation failed: {error}")
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
