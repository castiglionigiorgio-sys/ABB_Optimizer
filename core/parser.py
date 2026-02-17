import re
from dataclasses import dataclass, field
from typing import List


@dataclass
class Node:
    type: str
    raw: str


@dataclass
class Routine:
    name: str
    body: List[Node] = field(default_factory=list)


@dataclass
class Module:
    name: str
    routines: List[Routine] = field(default_factory=list)
    robtargets: dict = field(default_factory=dict)
    speeddata: dict = field(default_factory=dict)



@dataclass
class Program:
    modules: List[Module] = field(default_factory=list)


class RapidParser:

    def __init__(self, text: str):
        self.text = text

    # --------------------------------------------------

    def parse(self) -> Program:

        program = Program()

        modules = re.findall(
            r"MODULE\s+(\w+)(.*?)ENDMODULE",
            self.text,
            re.S | re.I
        )

        for mod_name, mod_body in modules:

            module = Module(mod_name)

            self._parse_robtargets(module, mod_body)
            self._parse_speeddata(module, mod_body)


            routines = re.findall(
                r"PROC\s+(\w+)\s*\(?.*?\)(.*?)ENDPROC",
                mod_body,
                re.S | re.I
            )

            for rname, rbody in routines:

                routine = Routine(rname)

                lines = rbody.splitlines()

                for line in lines:

                    line = line.strip()

                    if not line:
                        continue

                    # ignora commenti RAPID
                    if line.startswith("!"):
                        continue

                    if re.match(r"Move[JLC]", line, re.I):
                        routine.body.append(Node("MOVE", line))

                    elif line.startswith("Wait",):
                        routine.body.append(Node("WAIT", line))

                    elif line.startswith("Sync"):
                        routine.body.append(Node("SYNC", line))

                    else:
                        routine.body.append(Node("CALL", line))

                module.routines.append(routine)

            program.modules.append(module)

        return program

    def _parse_robtargets(self, module, text):

        matches = re.findall(
            r"robtarget\s+(\w+).*?\[\[\s*([-\d\.]+),([-\d\.]+),([-\d\.]+)",
            text,
            re.I | re.S
        )

        for name, x, y, z in matches:
            module.robtargets[name] = (
                float(x), float(y), float(z)
            )


    def _parse_speeddata(self, module, text):

        matches = re.findall(
            r"speeddata\s+(\w+).*?\[\s*([-\d\.]+)",
            text,
            re.I | re.S
        )

        for name, v in matches:
            module.speeddata[name] = float(v)
