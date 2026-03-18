# Main entry point for the attendance bot
import time
import os # Import os for path manipulation
from voice import recognizer
from voice.speaker import speak
from browser import automation
from utils import logger, data_handler
import config
import csv
from datetime import datetime

def main():
    """
    Main function to run the attendance bot.
    """
    # Hardcoded absolute path to test_attendance.html as requested
    ATTENDANCE_URL = "file:///C:/Users/qayum/Desktop/AIprojects/AttendanceBot/attendance_bot/test_attendance.html"
    
    logger.log_info("--- Attendance Bot Initializing ---")

    bot = None
    present_count = 0
    absent_count = 0
    attendance_records = []

    try:
        # 1. Initialize and open the browser
        bot = automation.AttendanceBot(ATTENDANCE_URL)
        if not bot.driver:
            logger.log_error("Failed to initialize browser. Exiting.")
            return

        bot.open_page()
        time.sleep(2)  # Give page time to load

        # 2. Get the list of students from the CSV file
        students = data_handler.read_students_from_csv("students.csv")
        if not students:
            logger.log_warning("Could not find any students in 'students.csv'. Exiting.")
            return

        print(f"Found {len(students)} students. Starting attendance call...")
        speak(f"Found {len(students)} students. Starting attendance call.")
        print("-" * 30)

        # 3. Iterate through each student
        for student_id, student_name in students: # Unpack the tuple directly
            print(f"Now checking: {student_name} ({student_id})")

            # a. Announce student's name and ID
            speak(f"Now checking: {student_name}, roll number {student_id}")
            
            # b. Listen for a voice response
            response = recognizer.listen_for_response(timeout=config.TIMEOUT_SECONDS)
            if response:
                print(f"Recognized: '{response}'")
            else:
                print("No speech recognized.")

            # c. Check if the response contains a present keyword
            if recognizer.check_if_present(response, config.PRESENT_KEYWORDS):
                # d. Mark as "P" if present
                mark = "P"
                status = "Present"
                present_count += 1
                result_text = "Result: PRESENT"
                speak("Present")
            else:
                # d. Mark as "A" if absent
                mark = "A"
                status = "Absent"
                absent_count += 1
                result_text = "Result: ABSENT"
                speak("Absent")

            # e. Record the result
            attendance_records.append({"ID": student_id, "Name": student_name, "Status": status})

            # f. Fill the attendance in the browser
            # Pass the actual student_id for marking
            bot.fill_attendance(student_id, mark) 
            
            # f. Print the result for the current student
            print(result_text)
            print("-" * 30)
            time.sleep(1)  # Pause between students

    except Exception as e:
        logger.log_error(f"A critical error occurred: {e}")
        print("\nAn error occurred. The bot will now shut down.")
    finally:
        # 4. Close the browser
        if bot:
            print("Attendance check complete. Closing browser.")
            speak("Attendance check complete.")
            # Add 5-second pause before closing browser as requested
            print("Pausing for 5 seconds before closing browser...")
            time.sleep(5) 
            bot.close()

        # 5. Save the summary to a CSV file
        if attendance_records:
            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            summary_filename = f"attendance_summary_{timestamp}.csv"
            try:
                with open(summary_filename, 'w', newline='', encoding='utf-8') as f:
                    writer = csv.DictWriter(f, fieldnames=["ID", "Name", "Status"])
                    writer.writeheader()
                    writer.writerows(attendance_records)
                print(f"\nAttendance summary saved to '{summary_filename}'")
            except Exception as e:
                logger.log_error(f"Failed to save summary file: {e}")

        # 6. Print the final summary
        print("\n--- Attendance Summary ---")
        print(f"Total Students: {present_count + absent_count}")
        print(f"Present: {present_count}")
        print(f"Absent: {absent_count}")
        print("--- Bot Shutting Down ---")

if __name__ == "__main__":
    main()
