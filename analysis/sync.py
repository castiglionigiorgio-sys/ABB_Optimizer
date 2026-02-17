class SyncSimulator:

    def apply(self, task_times):
        """
        Simulazione semplice sincronizzazione task.
        Il ciclo totale è il task più lento.
        """

        if not task_times:
            return 0.0, {}

        max_time = max(task_times.values())

        idle_times = {}

        for task, time in task_times.items():
            idle_times[task] = max_time - time

        return max_time, idle_times
