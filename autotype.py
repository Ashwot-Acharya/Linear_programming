import pandas as pd
import time
from pynput.keyboard import Controller, Key

def type_csv_values(csv_path, delay=0.5):


    print("started")
    df = pd.read_csv(csv_path, header=None)
    keyboard = Controller()

    print("Starting in 5 seconds. Focus the target window now...")
    time.sleep(5)

    for value in df[0]:
        keyboard.type(str(value))
        keyboard.press(Key.enter)
        keyboard.release(Key.enter)
        time.sleep(delay)

    print("Finished typing all values.")


type_csv_values("./objective_coefficients.csv")
time.sleep(5)  # import time
type_csv_values("./price.csv")
time.sleep(5)  # import time
type_csv_values("./m.csv")
time.sleep(5)  # import time
type_csv_values("./Road_Tax.csv")
time.sleep(5)  # import time
type_csv_values("./mpg.csv")