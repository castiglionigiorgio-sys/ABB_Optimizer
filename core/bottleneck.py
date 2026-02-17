class BottleneckAnalyzer:

    def analyze(self, stats):

        suggestions = []

        if stats["WaitTime"] > 0:
            suggestions.append(
                "Presenza di WaitTime: verificare possibilità di parallelizzazione."
            )

        if stats["MoveL"] > stats["MoveJ"]:
            suggestions.append(
                "Molti MoveL rilevati: valutare sostituzione con MoveJ dove possibile."
            )

        if stats["total"] > 50:
            suggestions.append(
                "Programma lungo: possibile ottimizzazione traiettorie."
            )

        if not suggestions:
            suggestions.append("Nessun collo di bottiglia evidente.")

        return suggestions
