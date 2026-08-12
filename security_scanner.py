import os
import sys

security_words = ["password", "api_key", "secret", "token"]
security_issue = False

for file in os.listdir("."):
    if file.endswith(".py") and file != "security_scanner.py":
        with open(file, "r") as f:
            lines = f.readlines()

        for line_number, line in enumerate(lines, start=1):
            for word in security_words:
                if word in line:
                    security_issue = True
                    print(
                        "Security issue found:",
                        word,
                        "in",
                        file,
                        "Line:",
                        line_number
                    )

if security_issue:
    sys.exit(1)
else:

    sys.exit(0)
