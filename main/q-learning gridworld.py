#استفاده از آرایه های نامپای
import numpy as np
#استفاده از رندوم برای اکشن های تصادفی ایجنت
import random
#برای مرتب شدن فانکشن ها را در فایل جدا تعریف کردم
import functions as f


#//////////////////////////////////////////////////////////////////////////////////////////////////
#چک کردن ممکن بودن یک حالت
def is_valid(state):
    r, c = state
    if r < 0 or r >= ROWS or c < 0 or c >= COLS:
        return False
    if state in BLOCK:
        return False
    return True

#تعریف کردن هر قدم یا اکشن و تاثیر اون حرکت روی حالت ایجنت
def step(state, action):
    r, c = state

    if action == 'up':
        next_state = (r - 1, c)
    elif action == 'down':
        next_state = (r + 1, c)
    elif action == 'left':
        next_state = (r, c - 1)
    else:
        next_state = (r, c + 1)

    if not is_valid(next_state):
        next_state = state
        reward = -0.2 #پاداش منفی تا بفهمد به دیوار خوردن بد است


    #برای اینکه کمترین تعداد قدم را برای رسیدن به هدف بردارد, پس برای هر قدم معمولی هم پاداشی کنفی میزاریم

    reward = TERMINALS.get(next_state, -0.04)
    done = next_state in TERMINALS
    #پس دادن حالت بعدی در حالت امکان و پاداش 
    return next_state, reward, done

#انتخاب هر کشن با توجه به نرخ اکتشاف و شانس
def choose_action(state):
    #با توجه به مقداری که دادیم فقط در بیست درصد مواقع شانسی عمل میکند
    if random.random() < epsilon:
        return random.choice(ACTIONS)
    r, c = state
    #بهترین تجربه ی قبلی
    return ACTIONS[np.argmax(Q[r, c])]
#//////////////////////////////////////////////////////////////////////////////////////////////////




# محیط دلخواه و گرفتن سایز آن
print("-------declaring the environment-------")
inr = f.get_inr()
print("-------------------------")
inc = f.get_inc()
print("-------------------------")
#چک کردن اندازه
inr, inc = f.check_s(inr, inc)
#دادن به ایجنت در صورت درست بودن
ROWS, COLS = int(inr), int(inc)

#گرفتن موانع
ob = f.check_ob(inr, inc)
print("##########################")
print(f"you chose to have {ob} obstacle/s!")

#مکان های موانع
BLOCK = f.rand_ob(ob,ROWS,COLS)
  
print("@@@@@@@@@@@@@@@@@@@@@@@@@@@")
print(f"the obstacle locations: \n {BLOCK}")
print("###########################")

#به صورت ستی از تاپل ها مجموعه ی موانع را میگذاریم
BLOCK = set(map(tuple, BLOCK)) 

#توضیح بهشت و جهنم )هردو در گوشه ی محیط)
TERMINALS = {
    (inr-1, inc-1): 1.0, #بهشت با پاداش مثبت
    (inr-2, inc-1): -1.0 #جهنم با پاداش منفی
}

#اکشن های موجود برای ایجنت
ACTIONS = ['up', 'down', 'left', 'right']
#تبدیل اکشن ها به ایندکس
ACTION_IDX = {a: i for i, a in enumerate(ACTIONS)}

#معیار های خود الگوریتم کیولرنینگ
alpha = 0.1 # نرخ یادگیری: هرچی به یک نزدیک تر

gamma = 0.99 # نرخ اینده نگری : هرچی به یک نزدیک تر باشه , پاداش آینده نگرانه تر براش مهم تره

epsilon = 0.2 # نرخ اکتشاف: هرچقدر به یک نزدیک تر باشد بیشتر شانسی و کمتر با توجه به تجربات قبلی عمل میکند

#تعداد دفعات تمرین ایجنت که هرچه بیشتر باشد بهتر است
episodes = 5000

#تعریف نشان دادن هر حالت
Q = np.zeros((ROWS, COLS, len(ACTIONS)))

# ----------ترینینگ یا تمرین ایجنت در محیط ----------
#حداکثر تعداد قدم در هر اپیزود
max_steps = ROWS * COLS * 4   

for ep in range(episodes):

    # شروع معتبر
    while True:
        #حالت اغازین
        state = (random.randint(0, ROWS-1), random.randint(0, COLS-1))
        if state not in BLOCK and state not in TERMINALS:
            break

    step_count = 0
    #شروع اکشن  ها در هر اپیزود
    while True:
        action = choose_action(state)
        next_state, reward, done = step(state, action)

        r, c = state
        nr, nc = next_state
        a = ACTION_IDX[action]
        
        #قرمول اصلی
        Q[r, c, a] += alpha * (
            reward + gamma * np.max(Q[nr, nc]) - Q[r, c, a]
        )

        state = next_state
        step_count += 1
        if done or step_count > max_steps:  
            break
    #برای نشان دادن تغییر در هر ضد اپیزود
    if ep % 100 == 0:
        for r in range(ROWS):
            row = ""
            for c in range(COLS):
                if (r, c) in BLOCK:
                    row += " # "
                elif (r, c) in TERMINALS:
                    row += " G " if TERMINALS[(r, c)] > 0 else " H "
                else:
                    best_action = ACTIONS[np.argmax(Q[r, c])]
                    arrow = {'up':'↑','down':'↓','left':'←','right':'→'}[best_action]
                    row += f" {arrow} "
            print(row)
        print("*********************************************")


# ---------- نقشه خروجی ----------
print("ّFinal Policy:")

for r in range(ROWS):
    row = ""
    for c in range(COLS):
        if (r, c) in BLOCK:
            row += " # "
        elif (r, c) in TERMINALS:
            row += " G " if TERMINALS[(r, c)] > 0 else " H "
        else:
            best_action = ACTIONS[np.argmax(Q[r, c])]
            arrow = {'up':'↑','down':'↓','left':'←','right':'→'}[best_action]
            row += f" {arrow} "
    print(row)
