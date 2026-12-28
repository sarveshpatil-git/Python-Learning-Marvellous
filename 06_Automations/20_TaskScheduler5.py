import datetime
import time
import schedule

def Display():  # Perform task
    print("Jay Ganesh...")

def main():
    print("Inside TaskScheduler", datetime.datetime.now())

    schedule.every(2).seconds.do(Display)

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()