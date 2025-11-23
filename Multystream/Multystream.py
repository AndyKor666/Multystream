import threading
import time
import random

drinks = ["Tea","Pepsi","Coffee","Fanta","Carcade","Cikory","Jivchik"]
names  = ["Andrew","Sofia","Ibrahim","Sasha","Afanasii","Anastasia","Oleg"]
actions = ["drink_inside","takeaway"]

def visit_cafe(person, drink):
    print(f"\n>> {person} approaches the cafe . . .")
    wait = random.uniform(0.3, 1.2)
    print(f"{person} is waiting in line ({wait:.1f} sec) . . .")
    time.sleep(wait)
    print(f"{person} orders {drink} . . .")
    prep = random.uniform(0.4, 1.5)
    print(f"Barista is preparing {drink} for {person} ({prep:.1f} sec) . . .")
    time.sleep(prep)
    action = random.choice(actions)
    if action == "drink_inside":
        print(f"{person} sits at a table and starts drinking {drink} . . .")
        drink_time = random.uniform(1.0, 3.0)
        time.sleep(drink_time)
        print(f"{person} finished the drink and leaves the cafe.")
    else:
        print(f"{person} takes {drink} to go and leaves immediately.")
    print(f">> {person} is gone . . .\n")
threads=[]
print("============== CAFE ==============")
print("----------------------------------")
for i in range(7):
    t = threading.Thread(target=visit_cafe, args=(names[i], drinks[i]))
    t.start()
    threads.append(t)
for t in threads:
    t.join()
print("----------------------------------")
print("==================================")