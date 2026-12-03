import logging
import random
logging.basicConfig(level=logging.DEBUG,
                    filename='reeev.log',
                    filemode='a',
                    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logging.info("starting...")
while True:
    try:
        c = random.randint(1,10)
        v = int(input())
        if c == v:
            logging.info("end...")
            break

        elif c < v:
            logging.info("MENSHE...")
            print("MENSHE")
        elif c > v:
            logging.info("bilshe...")
            print("bilse")
    except ValueError:
            print("Incorrect input data...")
            logging.error("Incorrect input data...")
