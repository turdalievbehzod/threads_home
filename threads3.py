import threading 
import time
import random

def sleep_time() -> str:
    """returns the name of thread after a few second sleep

    Returns:
        str:  result
    """
    rand = random.randint(1, 3)
    time.sleep(rand)
    name = threading.current_thread().name
    print(f"thread name: {name}")
    print("time:", time.time())

thr1 = threading.Thread(target=sleep_time)
thr1.start()
thr1.join()
thr2 = threading.Thread(target=sleep_time)
thr2.start()
thr2.join()
thr3 = threading.Thread(target=sleep_time)
thr3.start()
thr3.join()
thr4 = threading.Thread(target=sleep_time)
thr4.start()
thr4.join()
thr5 = threading.Thread(target=sleep_time)
thr5.start()
thr5.join()