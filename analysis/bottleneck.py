class BottleneckAnalyzer:

    def analyze(self, stats):

        suggestions = []

        total_time = (
            stats["motion_time"]
            + stats["wait_time"]
            + stats["overhead"]
        )

        if total_time == 0:
            return suggestions

        wait_ratio = stats["wait_time"] / total_time
        sync_ratio = stats["overhead"] / total_time

        # ---------------------------
        # WAIT bottleneck
        # ---------------------------
        if wait_ratio > 0.25:
            suggestions.append(
                "⚠ Alto tempo di attesa (>25%). "
                "Verificare WaitTime o handshake PLC."
            )

        # ---------------------------
        # SYNC bottleneck
        # ---------------------------
        if stats["syncs"] > 3:
            suggestions.append(
                "⚠ Molti SyncMove rilevati. "
                "Possibile blocco tra task robot."
            )

        # ---------------------------
        # MOTION density
        # ---------------------------
        if stats["moves"] > 150:
            suggestions.append(
                "⚠ Elevato numero di movimenti. "
                "Valutare blending (zone) o ottimizzazione percorso."
            )

        # ---------------------------
        # Robot idle
        # ---------------------------
        if wait_ratio < 0.05 and stats["moves"] < 20:
            suggestions.append(
                "⚠ Bassa attività robot. "
                "Possibile logica sequenziale inefficiente."
            )

        if not suggestions:
            suggestions.append("✅ Nessun bottleneck evidente rilevato.")

        return suggestions
