"""Tests of the installation of the tools."""

from __future__ import annotations

import io
import os
import tarfile
import tempfile
import unittest
import zipfile
from pathlib import Path

import setup_tools

CONTENT = b"program"


class UnpackTest(unittest.TestCase):
    def test_the_program_is_taken_out_of_a_zip_and_a_tar_archive(self):
        with tempfile.TemporaryDirectory() as folder:
            zipped, tarred = Path(folder) / "tool.zip", Path(folder) / "tool.tar.gz"
            with zipfile.ZipFile(zipped, "w") as archive:
                archive.writestr("tool", CONTENT)
            with tarfile.open(tarred, "w:gz") as archive:
                member = tarfile.TarInfo("tool")
                member.size = len(CONTENT)
                archive.addfile(member, io.BytesIO(CONTENT))
            for packed in (zipped, tarred):
                with self.subTest(packed.name):
                    program = Path(folder) / "tool"
                    program.unlink(missing_ok=True)
                    setup_tools.unpack_program(packed, program)
                    self.assertEqual(program.read_bytes(), CONTENT)
                    self.assertTrue(os.access(program, os.X_OK))
