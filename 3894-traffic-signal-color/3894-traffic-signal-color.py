class Solution:
    def trafficSignal(self, timer: int) -> str:
        # Timer at 0 seconds indicates the Green signal
        if timer == 0:
            return "Green"

        # Timer at exactly 30 seconds indicates the Orange signal
        if timer == 30:
            return "Orange"

        # Timer in the range (30, 90] indicates the Red signal
        if 30 < timer <= 90:
            return "Red"

        # Any other timer value is considered invalid
        return "Invalid"