import threading 

result = list()

def sqr(number: int=5) -> list:
    """returns a list with a squared number

    Args:
        number (int, optional): _description_. Defaults to 5.

    Returns:
        list: _description_
    """
    global result
    
    number**=2
    result.append(number)
    print(result) 

thr1 = threading.Thread(target=sqr)
thr1.start()
thr1.join()
thr2 = threading.Thread(target=sqr)
thr2.start()
thr2.join()
thr3 = threading.Thread(target=sqr)
thr3.start()
thr3.join()
thr4 = threading.Thread(target=sqr)
thr4.start()
thr4.join()
thr5 = threading.Thread(target=sqr)
thr5.start()
thr5.join()

# javob: agar kod to'g'ri yozilgan bo'lsa race condition bo'lishi mumkin