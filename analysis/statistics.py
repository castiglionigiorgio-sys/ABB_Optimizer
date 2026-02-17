class MotionStatistics:

    def analyze(self, program):

        stats = {
            "moves": 0,
            "waits": 0,
            "syncs": 0,
            "motion_time": 0.0,
            "wait_time": 0.0,
            "overhead": 0.0
        }

        for module in program.modules:
            for routine in module.routines:
                for node in routine.body:

                    if node.type == "MOVE":
                        stats["moves"] += 1
                        stats["motion_time"] += 0.2

                    elif node.type == "WAIT":
                        stats["waits"] += 1
                        stats["wait_time"] += 0.5

                    elif node.type == "SYNC":
                        stats["syncs"] += 1
                        stats["overhead"] += 0.15

        return stats
