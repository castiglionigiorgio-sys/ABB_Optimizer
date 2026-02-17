class MultitaskAnalyzer:

    def __init__(self, program):
        self.program = program

    def estimate(self, estimator):

        task_times = {}

        for module in self.program.modules:

            total_module_time = 0.0

            for routine in module.routines:
                total_module_time += estimator.estimate(routine)

            task_times[module.name] = total_module_time

        cycle_time = max(task_times.values()) if task_times else 0.0

        return task_times, cycle_time

