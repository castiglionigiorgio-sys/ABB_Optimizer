class TimelineBuilder:

    def build(self, debug_moves):

        timeline = []
        current_time = 0.0

        for move in debug_moves:

            start = current_time
            end = current_time + move["time"]

            timeline.append({
                "label": move["line"],
                "start": start,
                "end": end,
                "duration": move["time"]
            })

            current_time = end

        return timeline
