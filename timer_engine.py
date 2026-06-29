
class TimerEngine:
    def __init__(self):
        self.time_tracker = 0
        self.time_target = 0
        self.running_state = False
        self.mode_tracker = None

    def count_up(self):
        self.time_tracker += 1


    def count_down(self):
        if self.time_tracker > 0:
            self.time_tracker -= 1
        else:
            pass

    def is_cd_finished(self):
        if self.mode_tracker == "Countdown Timer":
            if self.time_tracker == 0:
                return True
        return False


    def reset_time(self):
        if self.mode_tracker == "Countdown Timer":
            self.time_tracker = self.time_target
        else:
            self.time_tracker = 0
        self.running_state = False


    def formatter(self):
        total = self.time_tracker
        hours = total // 3600
        remaining = total % 3600
        minutes = remaining // 60
        seconds = remaining % 60

        return f"{hours:02d}:{minutes:02d}:{seconds:02d}"

