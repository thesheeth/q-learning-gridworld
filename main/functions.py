import numpy as np
import random
#چک کردن عدد بودن ورودی طول
def get_inr():
    while True:
        try:
            return int(input("enter the width: "))
        except ValueError:
            print("it's not an integer!")


#همچنین چک کردن ورودی عرض
def get_inc():
    while True:
        try:
            return int(input("enter the height: "))
        except ValueError:
            print("it's not an integer!")


#برای اینکه حجم گرید زیاد نشود, پس اندازه های گرید را بین 4 تا 10 فقط ورودی میگیریم
def check_s(x,y): 
    while True:
          if 4 <= x <= 10 and 4 <= y <= 10:
              return x,y
          else:
              print("due to space management, please enter the dimentions between 4 to 10!")
              x = get_inr()
              y = get_inc()


#محدودیت تعداد موانع
def check_ob(x,y):
    while True:
        try:
            ob = int(input(f"how many obstacles do you want (from 0 to {min(x,y)})? "))
        except ValueError:
            print("it's not an integer!")
        else:
            if 0 > int(ob) or int(ob) > min(x,y) :
                print("invalid number go kill yourself! ")
            else:
                return ob
            

#دادن مقدار رندوم به موانع
def rand_ob(o,x,y):
    block = []

    if o >= 1:
        block.append([random.randint(1, x-2), random.randint(1, y-2)])
    if o >= 2:
        a = [random.randint(0, x-2), random.randint(1, y-2)]
        while a in block:
            a = [random.randint(0, x-2), random.randint(1, y-2)]
        block.append(a)
    if o >= 3:
        a = [random.randint(0, x-2), random.randint(1, y-2)]
        while a in block:
            a = [random.randint(0, x-2), random.randint(1, y-2)]
        block.append(a)
    if o >= 4:
        a = [random.randint(0, x-2), random.randint(1, y-2)]
        while a in block:
            a = [random.randint(0, x-2), random.randint(1, y-2)]
        block.append(a)
    if o >= 5:
        a = [random.randint(0, x-2), random.randint(1, y-2)]
        while a in block:
            a = [random.randint(0, x-2), random.randint(1, y-2)]
        block.append(a)
    if o >= 6:
        a = [random.randint(0, x-2), random.randint(1, y-2)]
        while a in block:
            a = [random.randint(0, x-2), random.randint(1, y-2)]
        block.append(a)
    if o >= 7:
        a = [random.randint(0, x-2), random.randint(1, y-2)]
        while a in block:
            a = [random.randint(0, x-2), random.randint(1, y-2)]
        block.append(a)
    if o >= 8:
        a = [random.randint(0, x-2), random.randint(1, y-2)]
        while a in block:
            a = [random.randint(0, x-2), random.randint(1, y-2)]
        block.append(a)
    if o >= 9:
        a = [random.randint(0, x-2), random.randint(1, y-2)]
        while a in block:
            a = [random.randint(0, x-2), random.randint(1, y-2)]
        block.append(a)
    if o >= 10:
        a = [random.randint(0, x-2), random.randint(1, y-2)]
        while a in block:
            a = [random.randint(0, x-2), random.randint(1, y-2)]
        block.append(a)

    if [x-2, y-1] in block or [x-1, y-1] in block:
        rand_ob(o,x,y)

    return np.array(block)
