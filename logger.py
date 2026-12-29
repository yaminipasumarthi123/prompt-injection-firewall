import datetime

def log_event(prompt, status, reason):

    time = datetime.datetime.now()

    with open("logs.txt", "a") as file:
        file.write(f"{time} | {prompt} | {status} | {reason}\n")