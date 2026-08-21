from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("The Life in the Box")
root.geometry("900x600")

home_page = Frame(root, bg="#080B0A")
notes_page = Frame(root, bg="#080B0A")
todo_page = Frame(root, bg="#080B0A")
pomo_page = Frame(root, bg="#080B0A")
money_page = Frame(root, bg="#080B0A")


def go_to_home():
    notes_page.pack_forget()
    todo_page.pack_forget()
    pomo_page.pack_forget()
    money_page.pack_forget()
    home_page.pack(fill="both", expand=True)

def go_to_notes():
    home_page.pack_forget()
    notes_page.pack(fill="both", expand=True)

def go_to_todo():
    home_page.pack_forget()
    todo_page.pack(fill="both", expand=True)

def go_to_pomo():
    home_page.pack_forget()
    pomo_page.pack(fill="both", expand=True)


def go_to_money():
    home_page.pack_forget()
    money_page.pack(fill="both", expand=True)


############################################################################### الشاشة الرئيسية (Home)##############################################################################

main_title = Label(home_page,
                    text="📦The Life in the Box📦",
                    font=("Arial", 24, "bold"),
                    fg="#0DB645",
                    bg="#080B0A")
main_title.pack(pady=30)


btn_notes = Button(home_page,
                   text="📋Notes📋",
                   width=30,
                   bg="#3D82F6",
                   fg="white",
                   command=go_to_notes)
btn_notes.pack(pady=10)


btn_todo = Button(home_page,
                  text="📌To-Do List📌",
                  width=30,
                  bg="#108838",
                  fg="white",
                  command=go_to_todo)
btn_todo.pack(pady=10)


btn_pomo = Button(home_page,
                  text="🍅Pomodoro🍅",
                  width=30,
                  bg="#7B45E8",
                  fg="white",
                  command=go_to_pomo)
btn_pomo.pack(pady=10)


btn_money = Button(home_page,
                   text="💸Money💸",
                   width=30,
                   bg="#9C790F",
                   fg="white",
                   command=go_to_money)
btn_money.pack(pady=10)

############################################################################### شاشة الملاحظات (Notes)##############################################################################

note_text = Text(notes_page,
                 width=40,
                 height=15,
                 bg="#0B1A14",
                 fg="white",
                 insertbackground="white")
note_text.pack(pady=20)


def save_note_file():
    my_file = open("notes.txt", "w")
    all_text = note_text.get("1.0", END)
    my_file.write(all_text)
    my_file.close()
    messagebox.showinfo("Saved", "Note Saved")

def clear_note_text():
    note_text.delete("1.0", END)

notes_buttons = Frame(notes_page, bg="#080B0A")
notes_buttons.pack(pady=5)

btn_save = Button(notes_buttons,
                  text="Save",
                  width=15,
                  bg="#20D15A",
                  fg="white",
                  command=save_note_file)
btn_save.pack(side="left", padx=5)

btn_clear = Button(notes_buttons,
                   text="Clear",
                   width=15,
                   bg="#FF3B4A",
                   fg="white",
                   command=clear_note_text)
btn_clear.pack(side="left", padx=5)

btn_back1 = Button(notes_page,
                   text="Back",
                   width=20,
                   bg="#3D82F6",
                   fg="white",
                   command=go_to_home)
btn_back1.pack(pady=10)

############################################################################### شاشة قائمة المهام (To-Do)##############################################################################
task_top = Frame(todo_page, bg="#080B0A")
task_top.pack(pady=15)

task_entry = Entry(task_top,
                    width=25,
                    bg="#0B1A14",
                    fg="white",
                    insertbackground="white")
task_entry.pack(side="left", padx=5)

task_listbox = Listbox(todo_page,
                        width=40,
                        height=10,
                        bg="#0B1A14",
                        fg="white",
                        selectbackground="#3D82F6")
task_listbox.pack()

def add_new_task():
    user_text = task_entry.get()
    if user_text != "":
        task_listbox.insert(END, user_text)
        task_entry.delete(0, END)

def delete_old_task():
    chosen_index = task_listbox.curselection()
    if chosen_index:
        task_listbox.delete(chosen_index)

def clear_all_tasks():
    task_listbox.delete(0, END)

btn_add = Button(task_top,
                 text="Add Task",
                 width=12,
                 bg="#20D15A",
                 fg="white",
                 command=add_new_task)
btn_add.pack(side="left", padx=5)


todo_buttons = Frame(todo_page, bg="#080B0A")
todo_buttons.pack(pady=10)


btn_delete = Button(todo_buttons,
                    text="Delete",
                    width=15,
                    bg="#FF3B4A",
                    fg="white",
                    command=delete_old_task)
btn_delete.pack(side="left", padx=5)


btn_clear_all = Button(todo_buttons,
                       text="Clear All",
                       width=15,
                       bg="#8A6B0F",
                       fg="white",
                       command=clear_all_tasks)
btn_clear_all.pack(side="left", padx=5)


btn_back2 = Button(todo_page,
                   text="Back",
                   width=20,
                   bg="#3D82F6",
                   fg="white",
                   command=go_to_home)
btn_back2.pack(pady=5)


############################################################################### شاشة مؤقت البومودورو (Pomodoro)######################################################
timer_seconds = 25 * 60
timer_running = False

timer_label = Label(pomo_page,
                    text="25:00",
                    font=("Arial", 35, "bold"),
                    bg="#080B0A",
                    fg="#FF6A1A")
timer_label.pack(pady=20)

def show_time_on_screen():
    
    total_minutes = timer_seconds // 60
    total_seconds = timer_seconds % 60
    timer_label.config(text=f"{total_minutes:02d}:{total_seconds:02d}")

def my_countdown_loop():
    global timer_seconds
    if timer_running == True:
        if timer_seconds > 0:
            timer_seconds = timer_seconds - 1
            show_time_on_screen()
            root.after(1000, my_countdown_loop)

def start_my_timer():
    global timer_running
    timer_running = True
    my_countdown_loop()


def stop_my_timer():
    global timer_running
    timer_running = False

def reset_my_timer():
    global timer_running, timer_seconds
    timer_running = False
    timer_seconds = 25 * 60
    show_time_on_screen()

def change_timer_5():
    global timer_seconds
    timer_seconds = 5 * 60
    show_time_on_screen()

def change_timer_15():
    global timer_seconds
    timer_seconds = 15 * 60
    show_time_on_screen()

def change_timer_25():
    global timer_seconds
    timer_seconds = 25 * 60
    show_time_on_screen()


time_buttons = Frame(pomo_page, bg="#080B0A")
time_buttons.pack(pady=5)

btn_time5 = Button(time_buttons,
                   text="5 Minutes",
                   width=12,
                   bg="#167A37",
                   fg="white",
                   command=change_timer_5)
btn_time5.pack(side="left", padx=3)

btn_time15 = Button(time_buttons,
                    text="15 Minutes",
                    width=12,
                    bg="#AA8412",
                    fg="white",
                    command=change_timer_15)
btn_time15.pack(side="left", padx=3)

btn_time25 = Button(time_buttons,
                    text="25 Minutes",
                    width=12,
                    bg="#FF6A1A",
                    fg="white",
                    command=change_timer_25)
btn_time25.pack(side="left", padx=3)

control_buttons = Frame(pomo_page, bg="#080B0A")
control_buttons.pack(pady=10)

btn_start = Button(control_buttons,
                   text="Start",
                   width=12,
                   bg="#2BB358",
                   fg="white",
                   command=start_my_timer)
btn_start.pack(side="left", padx=3)

btn_stop = Button(control_buttons,
                  text="Stop",
                  width=12,
                  bg="#FF3B4A",
                  fg="white",
                  command=stop_my_timer)
btn_stop.pack(side="left", padx=3)

btn_reset = Button(control_buttons,
                   text="Reset",
                   width=12,
                   bg="#7B45E8",
                   fg="white",
                   command=reset_my_timer)
btn_reset.pack(side="left", padx=3)

btn_back3 = Button(pomo_page,
                   text="Back",
                   width=20,
                   bg="#3D82F6",
                   fg="white",
                   command=go_to_home)
btn_back3.pack(pady=10)


############################################################################# شاشة الفلوس (Money)##############################################################################
my_money = 0
money_title = Label(money_page,
                    text="My Money",
                    font=("Arial", 24, "bold"),
                    fg="#20D15A",
                    bg="#080B0A")
money_title.pack(pady=20)

money_label = Label(money_page,
                    text="Money: 0 EGP",
                    font=("Arial", 20, "bold"),
                    fg="#F5B900",
                    bg="#080B0A")
money_label.pack(pady=10)

money_entry = Entry(money_page,
                    width=30,
                    bg="#0B1A14",
                    fg="white",
                    insertbackground="white")
money_entry.pack(pady=10)

def add_money():
    global my_money
    
    amount = money_entry.get()
    
    if amount != "":
        my_money = my_money + float(amount)
        money_label.config(text=f"Money: {my_money} EGP")
        money_entry.delete(0, END)  

def spend_money():
    global my_money
    
    amount = money_entry.get()
    
    if amount != "":
        my_money = my_money - float(amount)
        money_label.config(text=f"Money: {my_money} EGP")
        money_entry.delete(0, END)

money_buttons = Frame(money_page, bg="#080B0A")
money_buttons.pack(pady=10)

btn_add_money = Button(money_buttons,
                       text="Add",
                       width=15,
                       bg="#20D15A",
                       fg="white",
                       command=add_money)
btn_add_money.pack(side="left", padx=5)

btn_spend_money = Button(money_buttons,
                         text="Spend",
                         width=15,
                         bg="#FF3B4A",
                         fg="white",
                         command=spend_money)
btn_spend_money.pack(side="left", padx=5)

btn_back4 = Button(money_page,
                   text="Back",
                   width=20,
                   bg="#3D82F6",
                   fg="white",
                   command=go_to_home)
btn_back4.pack(pady=10)
home_page.pack(fill="both", expand=True)
root.mainloop()