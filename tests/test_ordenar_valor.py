"""Regression test for toUNASP/funcoes/ordenarValor.cpp.

Compiles the C++ source with g++ into a temporary directory and exercises
the CLI binary for: first word, second word, not-found word, and empty/EOF
input.  Skips the entire class when g++ is unavailable.
"""

import os
import shutil
import subprocess
import tempfile
import unittest


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _find_repo_root():
    """Return absolute path to the repository root."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.dirname(here)


def _source_path():
    return os.path.join(_find_repo_root(), "toUNASP", "funcoes", "ordenarValor.cpp")


# ---------------------------------------------------------------------------
# Test class
# ---------------------------------------------------------------------------

class OrdenarValorTest(unittest.TestCase):
    """Compile ordenarValor.cpp and verify CLI behaviour."""

    @classmethod
    def setUpClass(cls):
        # Skip only when the compiler is genuinely unavailable.
        cls.gxx = shutil.which("g++")
        if cls.gxx is None:
            raise unittest.SkipTest("g++ not found; skipping compilation tests")

        src = _source_path()
        if not os.path.isfile(src):
            # Missing source is a setup failure, never a skip.
            raise RuntimeError(f"Source file not found: {src}")

        # Compile in a temporary directory that must be removed on every
        # exit path (success or failure) so no leftovers remain.
        cls.tmpdir = tempfile.mkdtemp(prefix="ordenar_valor_test_")
        cls.binary = os.path.join(cls.tmpdir, "ordenarValor")

        try:
            result = subprocess.run(
                [cls.gxx, "-std=c++11", "-Wall", "-Wextra",
                 "-o", cls.binary, src],
                capture_output=True,
                text=True,
                timeout=30,
            )
        except BaseException:
            cls._cleanup_tmpdir()
            raise

        if result.returncode != 0:
            # A compilation failure is a genuine setup error, never a skip.
            cls._cleanup_tmpdir()
            raise RuntimeError(
                f"g++ compilation failed (exit {result.returncode}):\n"
                f"{result.stderr}"
            )

    @classmethod
    def _cleanup_tmpdir(cls):
        tmpdir = getattr(cls, "tmpdir", None)
        if tmpdir and os.path.isdir(tmpdir):
            shutil.rmtree(tmpdir, ignore_errors=True)
        cls.tmpdir = None

    @classmethod
    def tearDownClass(cls):
        cls._cleanup_tmpdir()

    # ------------------------------------------------------------------
    # Internal helper
    # ------------------------------------------------------------------

    def _run(self, stdin_text: str) -> subprocess.CompletedProcess:
        """Run the compiled binary with *stdin_text* piped to stdin."""
        return subprocess.run(
            [self.binary],
            input=stdin_text,
            capture_output=True,
            text=True,
            timeout=10,
        )

    # ------------------------------------------------------------------
    # Tests
    # ------------------------------------------------------------------

    def test_first_word_found(self):
        """'oi' should return the definition 'Cumprimento'."""
        proc = self._run("oi\n")
        self.assertEqual(proc.returncode, 0)
        # stdout contains the prompt and the definition
        self.assertIn("Cumprimento", proc.stdout)

    def test_second_word_found(self):
        """'tchau' should return the definition 'Despedida'."""
        proc = self._run("tchau\n")
        self.assertEqual(proc.returncode, 0)
        self.assertIn("Despedida", proc.stdout)

    def test_word_not_found(self):
        """A word not in the dictionary should print the not-found message."""
        proc = self._run("xyzzy\n")
        self.assertEqual(proc.returncode, 0)
        self.assertIn("Palavra nao encontrada", proc.stdout)

    def test_empty_input_eof(self):
        """Empty input (immediate EOF) should exit cleanly without crash."""
        proc = self._run("")
        # The program should not crash; it may print the prompt then nothing.
        self.assertEqual(proc.returncode, 0)


if __name__ == "__main__":
    unittest.main()
