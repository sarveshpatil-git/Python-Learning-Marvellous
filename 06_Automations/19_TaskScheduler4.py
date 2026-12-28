import sched
import datetime 
import time
import schedule

def Display() : #perform task
    print("Jay Ganesh...")

def main() :
    print("Inside TaskScheduler",datetime.datetime.now())
    schedule.every(5).seconds.do(Display)

    while True :
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__" :
    main()