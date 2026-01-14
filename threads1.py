import threading
import time
def thread_func() -> str:
    """shows the name of currently used thread

    Returns:
        threading: main function
    """
    time.sleep(1)
    print(threading.current_thread().name)

t1 = threading.Thread(target=thread_func)
t1.start()
t1.join()