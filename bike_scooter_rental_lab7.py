# ------------------------------------------------------------
# bike and scooter rental manager
# lab 7 - standard library and external package
# ------------------------------------------------------------
# feature: summarize rental totals and show a dated report
# install the external package before running:
# python -m pip install colorama

# ------------------------------------------------------------
# IMPORT MODULES
# ------------------------------------------------------------
from statistics import mean, median, multimode
from datetime import datetime
import colorama
from colorama import Fore, Style

# ------------------------------------------------------------
# SAMPLE RENTAL DATA
# ------------------------------------------------------------
rentals = [
    ["Avery", "Bike", 3, 41.25],
    ["Jordan", "Scooter", 2, 33.00],
    ["Taylor", "E-bike", 4, 79.20],
    ["Morgan", "Bike", 2, 27.50],
    ["Casey", "Scooter", 3, 49.50]
]

# ------------------------------------------------------------
# BUILD AND DISPLAY THE REPORT
# ------------------------------------------------------------
def show_report(records):
    if not records:
        print(Fore.YELLOW + "No rental records are available." + Style.RESET_ALL)
        return

    totals = [record[3] for record in records]
    rental_types = [record[1] for record in records]

    # datetime.now() gets the current date and time
    report_time = datetime.now()

    # strftime() formats the date for the report heading
    report_date = report_time.strftime("%B %d, %Y at %I:%M %p")

    # mean(), median(), and multimode() summarize the rental totals and types
    average_total = mean(totals)
    middle_total = median(totals)
    common_types = multimode(rental_types)

    print(Fore.CYAN + "\nBIKE AND SCOOTER RENTAL REPORT" + Style.RESET_ALL)
    print("Report created:", report_date)
    print("Number of rentals:", len(records))
    print(f"Average rental total: ${average_total:.2f}")
    print(f"Median rental total: ${middle_total:.2f}")
    print("Most common rental type(s):", ", ".join(common_types))

    print("\nINDIVIDUAL RENTALS")
    for record in records:
        print(f"{record[0]} | {record[1]} | {record[2]} hours | ${record[3]:.2f}")

    print(Fore.GREEN + "\nReport complete." + Style.RESET_ALL)

# ------------------------------------------------------------
# MAIN PROGRAM
# ------------------------------------------------------------
def main():
    # init() enables colorama's terminal color handling
    colorama.init(autoreset=True)

    # just_fix_windows_console() enables ANSI colors in Windows terminals
    colorama.just_fix_windows_console()

    print(Fore.GREEN + "Rental report system ready.")
    show_report(rentals)

    # deinit() restores the terminal color handling when finished
    colorama.deinit()

if __name__ == "__main__":
    main()
