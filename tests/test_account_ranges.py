"""Check notebook restart positions without executing any collection code."""

import json
import re
import unittest
from io import StringIO
from pathlib import Path

import pandas as pd


class AccountRanges(unittest.TestCase):
    def test_each_position_once(self):
        notebook = (
            Path(__file__).resolve().parents[1]
            / "scripts"
            / ("02_download_and_parse_accounts.ipynb")
        )
        cells = json.loads(notebook.read_text())["cells"]
        # Scale chunks down to two rows, with a partial final chunk.
        positions = list(range(1, 1572))
        csv = "position\n" + "".join(f"{i}\n" for i in positions)
        seen = []
        for cell in cells:
            source = "".join(cell["source"])
            if "chunksize=10000" not in source:
                continue
            skip = None
            if "skiprows" in source:
                match = re.search(r"skiprows=range\(1, (\d+)\*10000( \+ 1)?\)", source)
                chunks, extra = match.groups()
                skip = range(1, int(chunks) * 2 + bool(extra))
            last = int(re.search(r"if i >= (\d+):", source)[1])
            with pd.read_csv(StringIO(csv), chunksize=2, skiprows=skip) as reader:
                for i, frame in enumerate(reader):
                    seen.extend(frame.position)
                    if i >= last:
                        break
        self.assertEqual(len(seen), len(positions))
        self.assertEqual(seen, positions)
