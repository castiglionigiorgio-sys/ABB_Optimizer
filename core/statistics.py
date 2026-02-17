class MotionStatistics:

    def analyze(self, program_data):

        instructions = program_data["instructions"]

        stats = {
            "MoveJ": 0,
            "MoveL": 0,
            "WaitTime": 0,
            "total": len(instructions)
        }

        for instr_type, _ in instructions:
            if instr_type in stats:
                stats[instr_type] += 1

        return stats
