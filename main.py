from tkinter import *
from timer_ui import TimerUi
from timer_engine import TimerEngine

class MainController:
    def __init__(self):
        self.canvas = Tk()
        self.engine = TimerEngine()
        self.GUI = TimerUi(self.canvas)
        self.labels = self.GUI.labels()
        self.frame = self.GUI.frame()
        self.button = self.GUI.button()
        self.entry = self.GUI.entry()
        self.loop_id = None
        self.arrange_layout = self.GUI.arrange_layout()
        self.connection()
        self.canvas.mainloop()

    def clear_label(self):
        """clears the old instructions."""
        self.GUI.instruction_label.pack_forget()

    def pause_clock(self):
        self.engine.running_state = False

    def reset_clock(self):
        self.engine.running_state = False
        if self.loop_id is None:
            pass
        else:
            self.canvas.after_cancel(self.loop_id)
        self.engine.reset_time()
        self.GUI.clock_label.config(text = self.engine.formatter())

    def stop_clock(self):
        self.engine.running_state = False
        if self.loop_id is None:
            pass
        else:
            self.canvas.after_cancel(self.loop_id)


    def clock_loop(self):
        if self.engine.running_state:
            if self.engine.mode_tracker == "Stopwatch":
                self.clear_label()
                self.engine.count_up()
                time_text = self.engine.formatter()
                self.GUI.clock_label.config(text=time_text)
            elif self.engine.mode_tracker == "Countdown Timer":
                self.clear_label()
                self.engine.count_down()
                time_text = self.engine.formatter()
                self.GUI.clock_label.config(text=time_text)
                if self.engine.is_cd_finished():
                    self.engine.running_state = False
                    self.GUI.instruction_label.config(text="Time's Up!", font=("Calibre", 10, "bold"), )
                    self.GUI.instruction_label.pack()

        self.loop_id = self.canvas.after(1000, self.clock_loop)

    def start_clock(self):
        self.clear_label()
        if self.engine.mode_tracker not in ["Countdown Timer" , "Stopwatch"]:
            self.GUI.instruction_label.config(text= "Please select the mode first!", font=("Calibre", 10, "bold"),)
            self.GUI.instruction_label.pack()
        else:
            if self.engine.running_state:
                pass
            else:
                self.engine.running_state = True
                if self.loop_id is None:
                    pass
                else:
                    self.canvas.after_cancel(self.loop_id)
                self.canvas.after(1000, self.clock_loop)

    def stopwatch(self):
        self.clear_label()
        self.engine.running_state = False
        self.engine.mode_tracker = "Stopwatch"
        self.engine.reset_time()

    def countdown(self):
        self.clear_label()
        self.engine.running_state = False
        self.engine.mode_tracker = "Countdown Timer"
        user_input = self.GUI.target_box.get()
        if user_input.isdigit():
            self.engine.time_target = int(user_input)
        else:
            self.GUI.instruction_label.config(text="Please set the target first, with numbers only!"
                                                   , font=("Calibre", 10, "bold"), )
            self.GUI.instruction_label.pack()

        self.engine.reset_time()

    def connection(self):
        self.GUI.timer_button.config(command=self.countdown)
        self.GUI.sw_button.config(command=self.stopwatch)

        self.GUI.start_button.config(command=self.start_clock)
        self.GUI.pause_button.config(command=self.pause_clock)
        self.GUI.reset_button.config(command=self.reset_clock)
        self.GUI.stop_button.config(command=self.stop_clock)

controller = MainController()
