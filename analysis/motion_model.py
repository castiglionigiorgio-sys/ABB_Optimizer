import math


class MotionModel:

    def __init__(self, module):
        self.targets = module.robtargets
        self.speeds = module.speeddata
        self.acc = 2000.0  # mm/s² default ABB approx

    # -------------------------------------

    def move_time(self, line, last_target):

        parts = line.replace(",", "").split()

        if len(parts) < 3:
            return 0.1, last_target

        target = parts[1]
        speed = parts[2]

        if target not in self.targets:
            return 0.1, last_target

        if speed not in self.speeds:
            return 0.1, target

        if last_target not in self.targets:
            return 0.1, target

        p1 = self.targets[last_target]
        p2 = self.targets[target]

        d = math.dist(p1, p2)
        v = self.speeds[speed]

        t = self._trapezoidal_time(d, v)

        return t, target

    # -------------------------------------

    def _trapezoidal_time(self, d, v):

        t_acc = v / self.acc
        d_acc = 0.5 * self.acc * t_acc ** 2

        if d < 2 * d_acc:
            return 2 * math.sqrt(d / self.acc)

        return 2 * t_acc + (d - 2 * d_acc) / v
