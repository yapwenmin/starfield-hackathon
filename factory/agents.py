import re

PLANNER = ("You are the Planner of a software factory. Given a stage spec and the current files, "
           "write a short numbered implementation plan. Be concrete about files and functions.")
BUILDER = ("You are the Builder. Implement the plan. Reply ONLY with files in this format, one per block:\n"
           "### FILE: path/relative/to/workspace\n```\nfull file content\n```\n"
           "Always output complete files. Do not break earlier stages.")
REVIEWER = ("You are the Reviewer. You are given test output from a failing stage. "
            "Diagnose the root cause in 2-5 lines and say exactly what the Builder must change.")


def parse_files(text):
    out = {}
    for m in re.finditer(r"### FILE: (.+?)\n```[^\n]*\n(.*?)```", text, re.S):
        out[m.group(1).strip()] = m.group(2)
    return out


class Agent:
    def __init__(self, name, system, llm, bus):
        self.name, self.system, self.llm, self.bus = name, system, llm, bus

    def think(self, prompt):
        return self.llm.chat(self.system, prompt)
