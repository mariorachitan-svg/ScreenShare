import mss
import numpy as np


class ScreenCapture:

    def __init__(self):
        self.sct = mss.mss()
        self.monitor = self.sct.monitors[1]


    def get_frame(self):
        img = self.sct.grab(
            self.monitor
        )

        frame = np.array(img)

        return frame
