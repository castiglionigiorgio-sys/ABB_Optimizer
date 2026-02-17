import re

from analysis.motion_model import MotionModel


class CycleEstimator:

    def __init__(self, module):
        self.module = module
        self.motion = MotionModel(module)


    def estimate(self, routine):

        total_time = 0.0

        for node in routine.body:

            last_target = None

        for node in routine.body:

            if node.type == "MOVE":
                t, last_target = self.motion.move_time(
                    node.raw,
                    last_target
                )
                total_time += t


            elif node.type == "WAIT":
                match = re.search(r"([\d\.]+)", node.raw)
                if match:
                    total_time += float(match.group(1))
                else:
                    total_time += 0.5

            elif node.type == "CALL":
                total_time += 0.05

        return total_time

from analysis.motion_model import MotionModel
