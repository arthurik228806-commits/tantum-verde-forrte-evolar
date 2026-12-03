import logging

logging.basicConfig(level=logging.DEBUG,
                    filename='lorte.log',
                    filemode='a',
                    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logging.info("starting...")
while True:

    a = int(input("login"))
    b = int(input("parol"))
    v = int(input("vik"))
    c = int(input("login"))
    m = int(input("parol"))
    d = int(input("vik"))
    if a == c:
        if b == m:
            if v == d:
                print("vi viishli v sistemu")

    if a != c:
        logging.error("err login")
        print("err login")
        exit()
    if b != m:
        logging.error("err parol")
        print("err parol")
        exit()
    if v != d:
        logging.error("err age")
        print("err age")
        exit()

