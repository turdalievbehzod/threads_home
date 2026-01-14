import threading 
import time

count = 0
def iteration() -> str:
    for i in range(3):
        global count
        count+=1
        print(f"{count}. {threading.current_thread().name}")
        time.sleep(1)
        
thr1 = threading.Thread(target=iteration)
thr1.start()
thr1.join()
thr2 = threading.Thread(target=iteration)
thr2.start()
thr2.join()