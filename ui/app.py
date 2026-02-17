
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QPushButton,
    QFileDialog,
    QTextEdit,
    QVBoxLayout,
    QWidget
)

from pathlib import Path

from core.parser import RapidParser
from analysis.estimator import CycleEstimator
from analysis.multitask import MultitaskAnalyzer
from analysis.sync import SyncSimulator

from analysis.statistics import MotionStatistics

from analysis.bottleneck import BottleneckAnalyzer

from analysis.top_consumers import TopTimeConsumers

from analysis.timeline import TimelineBuilder




class OptimizerApp(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("ABB RAPID Optimizer")
        self.resize(800,600)

        layout = QVBoxLayout()

        self.load_btn = QPushButton("Load RAPID File")
        self.analyze_btn = QPushButton("Analyze")
        self.output = QTextEdit()

        layout.addWidget(self.load_btn)
        layout.addWidget(self.analyze_btn)
        layout.addWidget(self.output)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

        self.load_btn.clicked.connect(self.load_file)
        self.analyze_btn.clicked.connect(self.analyze)

        self.file_path = None

    # -------------------------

    def load_file(self):

        file,_ = QFileDialog.getOpenFileName(
            self,
            "Open RAPID module",
            "",
            "RAPID Files (*.mod *.sys)"
        )

        if file:
            self.file_path = Path(file)
            self.output.append(f"Loaded: {file}")

    # -------------------------

    def analyze(self):

        if not self.file_path:
            self.output.append("No file loaded.")
            return

        text = self.file_path.read_text(errors="ignore")

        program = RapidParser(text).parse()

        stats_engine = MotionStatistics()
        stats = stats_engine.analyze(program)

        bottleneck = BottleneckAnalyzer()
        suggestions = bottleneck.analyze(stats)


        module = program.modules[0]

        estimator = CycleEstimator(module)
        multitask = MultitaskAnalyzer(program)

        times,cycle = multitask.estimate(estimator)

        sync = SyncSimulator()
        cycle,idle = sync.apply(times)

        self.output.append("\n=== ANALYSIS RESULT ===")
        self.output.append(f"Cycle Time: {cycle:.3f}s")

        self.output.append("\n--- Motion Statistics ---")
        self.output.append("\n--- Bottleneck Analysis ---")

        for s in suggestions:
            self.output.append(s)

        self.output.append(f"Moves: {stats['moves']}")
        self.output.append(f"Waits: {stats['waits']}")
        self.output.append(f"Sync points: {stats['syncs']}")

        self.output.append(f"Motion time: {stats['motion_time']:.3f}s")
        self.output.append(f"Waiting time: {stats['wait_time']:.3f}s")
        self.output.append(f"Overhead: {stats['overhead']:.3f}s")


        for t,v in times.items():
            self.output.append(f"{t}: {v:.3f}s")

        for t,v in idle.items():
            self.output.append(f"{t} idle: {v:.3f}s")
        
        program = RapidParser(text).parse()

        timeline_builder = TimelineBuilder()
        timeline = timeline_builder.build(debug_moves)