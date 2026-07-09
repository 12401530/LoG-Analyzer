from datetime import datetime

# Terminal colors
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
RESET = "\033[0m"

# Ask user for log file
filename = input("Enter the log file name: ")

# Display menu
print("\n========================")
print("   LOG ANALYZER MENU")
print("========================")
print("1. Generate Report")
print("2. Show User Summary")
print("3. Exit")

choice = input("Enter your choice (1-3): ")

try:
    # Open and read log file
    with open(filename, "r") as file:
        logs = file.readlines()

    # Counters
    error_count = 0
    warning_count = 0
    info_count = 0

    # Store failed login usernames
    failed_logins = []

    # Dictionary to count failed logins for each user
    user_count = {}

    ip_count = {}
    # Analyze each log line
    for line in logs:

        # Count log levels
        if "ERROR" in line:
            error_count += 1

        elif "WARNING" in line:
            warning_count += 1

        elif "INFO" in line:
            info_count += 1

        # Detect failed logins
        if "Failed password for" in line:
            words = line.split()
            username = words[6]
            ip = words[8]

            failed_logins.append(username)

            if username in user_count:
                user_count[username] += 1
            else:
                user_count[username] = 1

            if ip in ip_count:
                ip_count[ip] += 1
            else:
                ip_count[ip] = 1

    # Generate report
    
    with open("report.txt", "w") as report:

        report.write("LOG ANALYSIS REPORT\n")
        report.write("===================\n\n")

        current_time = datetime.now()
        report.write("Generated on: " + str(current_time) + "\n\n")

        report.write("Failed Login Users\n")
        report.write("------------------\n")

        for user in failed_logins:
            report.write("Failed User: " + user + "\n")

        report.write("\n")

        report.write("Log Summary\n")
        report.write("-----------\n")
        report.write("ERROR   : " + str(error_count) + "\n")
        report.write("WARNING : " + str(warning_count) + "\n")
        report.write("INFO    : " + str(info_count) + "\n\n")

        report.write("Total Failed Logins: " +
                     str(len(failed_logins)) + "\n")

        with open("report.csv", "w") as csv_file:
            csv_file.write("Username,Failed Attempts\n")

            for user in user_count:
                csv_file.write(f"{user},{user_count[user]}\n")

    # Menu options
    if choice == "1":

        print(GREEN + "Report generated successfully!" + RESET)

        print("\nLOG SUMMARY")
        print("====================")
        print("ERROR   :", error_count)
        print("WARNING :", warning_count)
        print("INFO    :", info_count)

        if len(failed_logins) >= 3:
            print(RED + "\nALERT: Multiple failed login attempts detected!" + RESET)
        else:
            print(GREEN + "\nSystem looks normal." + RESET)

        print("\nUser Login Summary")
        print("------------------")

        for user in user_count:
            print(user, ":", user_count[user])

    elif choice == "2":

        print("\nUser Login Summary")
        print("------------------")

        for user in user_count:
            print(user, ":", user_count[user])
 
        print("\nIP Address Summary")
        print("------------------")

        for ip in ip_count:
            print(ip, ":", ip_count[ip])

        print("\nSuspicious IPs")
        print("------------------")

        found = False

        for ip in ip_count:
            if ip_count[ip] >= 3:
                print(ip)

                found = True

        if not found:
            print("No suspicious IPs detected.")

    elif choice == "3":

        print("Thank you for using Log Analyzer!")

    else:

        print("Invalid choice!")

except FileNotFoundError:

    print(RED + "File not found!" + RESET)
    print("Please check the filename and try again.")
    
    
    
    
    
    
