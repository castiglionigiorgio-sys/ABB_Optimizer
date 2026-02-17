from core.parser import RapidParser

from core.statistics import MotionStatistics

from core.estimator import CycleEstimator

from core.bottleneck import BottleneckAnalyzer


class ApplicationController:

    def __init__(self):
        print("Controller inizializzato")

    def run_analysis(self, file_path):

        print(f"Analisi avviata su: {file_path}")

        with open(file_path, "r", encoding="utf-8") as f:
            program_text = f.read()

        parser = RapidParser(program_text)
        program = parser.parse()

        print("Risultato parsing:", program)

        stats_engine = MotionStatistics()
        stats = stats_engine.analyze(program)

        print("Statistiche movimento:", stats)

        estimator = CycleEstimator()
        estimate = estimator.estimate(stats)

        print("Tempo ciclo stimato:", estimate)

        bottleneck = BottleneckAnalyzer()
        suggestions = bottleneck.analyze(stats)

        print("Suggerimenti ottimizzazione:")
        for s in suggestions:
            print("-", s)
