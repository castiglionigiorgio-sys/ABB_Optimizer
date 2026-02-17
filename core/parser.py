import re


class RapidParser:

    def __init__(self, text):
        self.text = text

    def parse(self):

        print("Parsing RAPID...")

        instructions = []

        for line in self.text.splitlines():
            line = line.strip()

            if line.startswith("MoveJ"):
                instructions.append(("MoveJ", line))

            elif line.startswith("MoveL"):
                instructions.append(("MoveL", line))

            elif line.startswith("WaitTime"):
                instructions.append(("WaitTime", line))

        return {
            "instruction_count": len(instructions),
            "instructions": instructions
        }
