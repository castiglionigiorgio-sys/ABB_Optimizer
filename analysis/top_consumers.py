class TopTimeConsumers:

    def analyze(self, debug_moves, limit=5):

        if not debug_moves:
            return []

        sorted_moves = sorted(
            debug_moves,
            key=lambda m: m["time"],
            reverse=True
        )

        return sorted_moves[:limit]
