import csv
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

FILENAME = "study_log.csv"


# Phase 2: StudySession Class with constructor
class StudySession:
    def __init__(self, day, subject, minutes):
        self.day = int(day)
        self.subject = subject.strip()
        self.minutes = int(minutes)

    def to_list(self):
        return [self.day, self.subject, self.minutes]


# Option 1: Add a new study session to CSV
def add_session():
    try:
        day = int(input("Enter day (1=Mon to 7=Sun): "))
        if day < 1 or day > 7:
            print("Error: Day must be between 1 and 7.")
            return

        subject = input("Enter subject name: ").strip()
        if not subject:
            print("Error: Subject cannot be empty.")
            return

        minutes = int(input("Enter minutes studied: "))
        if minutes <= 0:
            print("Error: Minutes must be a positive whole number.")
            return

        session = StudySession(day, subject, minutes)

        with open(FILENAME, mode="a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(session.to_list())

        print("Session saved successfully!")

    except ValueError:
        print("Error: Please enter valid whole numbers for day and minutes.")


# Option 2: View all saved sessions from CSV
def view_sessions():
    try:
        with open(FILENAME, mode="r") as file:
            reader = csv.reader(file)
            header = next(reader, None)
            rows = list(reader)

            if not rows:
                print("No study sessions found.")
                return

            print("\n--- Saved Study Sessions ---")
            print(f"{'Day':<6} {'Subject':<15} {'Minutes':<10}")
            print("-" * 32)
            for row in rows:
                if len(row) == 3:
                    print(f"{row[0]:<6} {row[1]:<15} {row[2]:<10}")

    except FileNotFoundError:
        print(f"Error: '{FILENAME}' not found. Please create or add a session first.")


# Phase 3: Option 3 - Show Study Time Summary using NumPy & Pandas
def show_summary():
    try:
        df = pd.read_csv(FILENAME)

        if df.empty:
            print("No data available to summarize.")
            return

        minutes_array = np.array(df["minutes"], dtype=int)

        total_minutes = np.sum(minutes_array)
        avg_minutes = np.mean(minutes_array)
        longest_session = np.max(minutes_array)

        print("\n=== Study Time Summary (NumPy) ===")
        print(f"Total Study Time        : {total_minutes} minutes")
        print(f"Average Minutes/Session : {avg_minutes:.2f} minutes")
        print(f"Longest Study Session   : {longest_session} minutes")

        subject_summary = df.groupby("subject")["minutes"].sum()
        day_summary = df.groupby("day")["minutes"].sum().sort_index()

        print("\n--- Total Minutes by Subject (Pandas) ---")
        for subj, mins in subject_summary.items():
            print(f"{subj:<15}: {mins} mins")

        print("\n--- Total Minutes by Day (Pandas) ---")
        for day, mins in day_summary.items():
            print(f"Day {day:<11}: {mins} mins")

    except FileNotFoundError:
        print(f"Error: '{FILENAME}' not found. Cannot generate summary.")
    except Exception as e:
        print(f"Error reading data: {e}")


# Phase 4: Option 4 - Display and Save Bar Chart & Line Chart
def display_charts():
    try:
        df = pd.read_csv(FILENAME)

        if df.empty:
            print("No data available to plot charts.")
            return

        # 1. Bar Chart: Total minutes by subject (Seaborn)
        subject_data = df.groupby("subject", as_index=False)["minutes"].sum()
        plt.figure(figsize=(7, 4))
        sns.barplot(data=subject_data, x="subject", y="minutes", hue="subject", palette="viridis", legend=False)
        plt.title("Total Study Minutes by Subject")
        plt.xlabel("Subject")
        plt.ylabel("Total Minutes Studied")
        plt.tight_layout()
        plt.savefig("subject_bar_chart.png")
        print("Saved 'subject_bar_chart.png'")
        plt.show()

        # 2. Line Chart: Total minutes by day in day order (Matplotlib)
        day_data = df.groupby("day")["minutes"].sum().sort_index()
        plt.figure(figsize=(7, 4))
        plt.plot(day_data.index, day_data.values, marker="o", linestyle="-", color="royalblue", linewidth=2)
        plt.title("Total Study Minutes by Day (Day Order)")
        plt.xlabel("Day (1 = Monday to 7 = Sunday)")
        plt.ylabel("Total Minutes Studied")
        plt.xticks(range(1, 8))
        plt.grid(True, linestyle="--", alpha=0.6)
        plt.tight_layout()
        plt.savefig("daily_line_chart.png")
        print("Saved 'daily_line_chart.png'")
        plt.show()

    except FileNotFoundError:
        print(f"Error: '{FILENAME}' not found. Cannot generate charts.")
    except Exception as e:
        print(f"Error generating charts: {e}")


# Phase 1: Main Console Menu
def main():
    while True:
        print("\n=== Weekly Study Time Tracker ===")
        print("1. Add a session")
        print("2. View saved sessions")
        print("3. Show a summary")
        print("4. Display charts")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_session()
        elif choice == "2":
            view_sessions()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            display_charts()
        elif choice == "5":
            print("Exiting program. Keep studying!")
            break
        else:
            print("Invalid choice! Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()