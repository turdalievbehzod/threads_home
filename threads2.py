import threading 
import time

def timer() -> str:
    """ returns the name and time of thread

    Returns:
        threading: _description_
    """
    name = threading.current_thread().name
    print(f"thread name: {name}")
    print("time:", time.time())

thr1 = threading.Thread(target=timer)
thr1.start()
thr1.join()
thr2 = threading.Thread(target=timer)
thr2.start()
thr2.join()
thr3 = threading.Thread(target=timer)
thr3.start()
thr3.join()
thr4 = threading.Thread(target=timer)
thr4.start()
thr4.join()