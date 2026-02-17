class CycleEstimator:

    def estimate(self, stats):

        # tempi simulati (poi useremo modelli reali ABB)
        time_map = {
            "MoveJ": 0.8,
            "MoveL": 1.2,
            "WaitTime": 1.0
        }

        total_time = 0.0

        for key, value in stats.items():
            if key in time_map:
                total_time += value * time_map[key]

        return {
            "estimated_cycle_time": round(total_time, 2)
        }
