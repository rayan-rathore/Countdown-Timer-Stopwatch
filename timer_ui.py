from tkinter import *

class TimerUi:
    def __init__(self, window):
        self.window = window
        self.title = ["Countdown Timer" , "Stopwatch"]
        self.w_size = window.geometry("500x300")
        self.target_box = None
        self.target_label = None
        self.clock_label = None
        self.instruction_label = None
        self.timer_button = None
        self.sw_button = None
        self.start_button = None
        self.pause_button = None
        self.reset_button = None
        self.stop_button = None
        self.button_frame = None

    def labels(self):
        self.clock_label = Label(self.window, text="00:00:00", font=("Calibre", 30, "bold"),)
        self.target_label = Label(self.window, text="Countdown Target", font=("Calibre", 10, "bold"),)
        self.instruction_label = Label(self.window, text="Please enter numbers only!", font=("Calibre", 10, "bold"),)

    def entry(self):
        self.target_box = Entry(self.window, font=("Arial", 14), width=10, justify="center")
        self.target_box.focus()
        #self.target_box.bind('<Return>', start_count)


    def frame(self):
        self.button_frame = Frame(self.window, bg="lightgray", bd=2, relief="groove")



    def button(self):
        self.timer_button = Button(self.window, text=self.title[0], font=("Arial", 12, "bold"), )
        self.sw_button = Button(self.window, text=self.title[1], font=("Arial", 12, "bold"), )

        self.start_button = Button(self.button_frame, text="Start", font=("Arial", 8, "bold"), )
        self.pause_button = Button(self.button_frame, text="Pause", font=("Arial", 8, "bold"), )
        self.reset_button = Button(self.button_frame, text="Reset", font=("Arial", 8, "bold"), )
        self.stop_button = Button(self.button_frame, text="Stop", font=("Arial", 8, "bold"), )

    def arrange_layout(self):
        self.timer_button.pack()
        self.sw_button.pack()
        self.clock_label.pack()
        self.target_label.pack()
        #self.instruction_label.pack()
        self.target_box.pack()

        self.button_frame.pack()
        self.start_button.pack(side="left", padx=5)
        self.pause_button.pack(side="left", padx=5)
        self.reset_button.pack(side="left", padx=5)
        self.stop_button.pack(side="left", padx=5)


