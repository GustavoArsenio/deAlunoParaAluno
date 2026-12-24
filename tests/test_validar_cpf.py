"""Regression test for toUNASP/ValidarCPF/CPF.c.

Compiles the C source with gcc (-std=c99 -Wall -Wextra -Werror) into a
temporary directory and exercises the CLI binary for: valid synthetic CPF,
invalid checksum, repeated digits, short input, long input, non-digit input,
EOF, and embedded NUL byte.  Skips the entire class when gcc is unavailable.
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
    return os.path.join(
        _find_repo_root(), "toUNASP", "ValidarCPF", "CPF.c"
    )


def _generate_valid_cpf(base9: str) -> str:
    """Given 9 base digits, compute the two check digits and return 11-digit CPF.

    This is a pure-Python reimplementation of the standard CPF checksum
    algorithm, used only to build synthetic test inputs — never reads any
    real data.
    """
    assert len(base9) == 9 and base9.isdigit()

    # First check digit: weights 10..2 over positions 0..8
    s = sum(int(base9[i]) * (10 - i) for i in range(9))
    r = s % 11
    d1 = 0 if r < 2 else 11 - r

    # Second check digit: weights 11..2 over positions 0..9 (including d1)
    partial = base9 + str(d1)
    s = sum(int(partial[i]) * (11 - i) for i in range(10))
    r = s % 11
    d2 = 0 if r < 2 else 11 - r

    return base9 + str(d1) + str(d2)


# ---------------------------------------------------------------------------
# Test class
# ---------------------------------------------------------------------------

class ValidarCPFTest(unittest.TestCase):
    """Compile CPF.c and verify CLI behaviour."""

    @classmethod
    def setUpClass(cls):
        # Skip only when the compiler is genuinely unavailable.
        cls.gcc = shutil.which("gcc")
        if cls.gcc is None:
            raise unittest.SkipTest("gcc not found; skipping compilation tests")

        src = _source_path()
        if not os.path.isfile(src):
            raise RuntimeError(f"Source file not found: {src}")

        cls.tmpdir = tempfile.mkdtemp(prefix="validar_cpf_test_")
        cls.binary = os.path.join(cls.tmpdir, "CPF")

        try:
            result = subprocess.run(
                [cls.gcc, "-std=c99", "-Wall", "-Wextra", "-Werror",
                 "-o", cls.binary, src],
                capture_output=True,
                text=True,
                timeout=30,
            )
        except BaseException:
            cls._cleanup_tmpdir()
            raise

        if result.returncode != 0:
            cls._cleanup_tmpdir()
            raise RuntimeError(
                f"gcc compilation failed (exit {result.returncode}):\n"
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

    def _run(self, stdin_bytes: bytes) -> subprocess.CompletedProcess:
        """Run the compiled binary with *stdin_bytes* piped to stdin."""
        return subprocess.run(
            [self.binary],
            input=stdin_bytes,
            capture_output=True,
            timeout=10,
        )

    # ------------------------------------------------------------------
    # Tests
    # ------------------------------------------------------------------

    def test_valid_cpf(self):
        """A synthetically generated valid CPF should return exit code 0."""
        cpf = _generate_valid_cpf("123456789")
        proc = self._run(cpf.encode() + b"\n")
        self.assertEqual(proc.returncode, 0)
        self.assertIn(b"Formato e checksum validos.", proc.stdout)

    def test_known_synthetic_checksum_vector(self):
        """A fixed synthetic vector anchors the checksum independently of the helper."""
        proc = self._run(b"86420975310\n")
        self.assertEqual(proc.returncode, 0)

    def test_invalid_checksum(self):
        """A CPF with wrong check digits should return exit code 1."""
        # Take a valid CPF and change the last digit
        cpf = _generate_valid_cpf("987654321")
        broken = cpf[:10] + str((int(cpf[10]) + 1) % 10)
        proc = self._run(broken.encode() + b"\n")
        self.assertEqual(proc.returncode, 1)

    def test_repeated_digits(self):
        """An 11-digit repeated sequence should be rejected."""
        proc = self._run(b"11111111111\n")
        self.assertEqual(proc.returncode, 1)

    def test_short_input(self):
        """Fewer than 11 digits should be rejected."""
        proc = self._run(b"1234567890\n")
        self.assertEqual(proc.returncode, 1)

    def test_long_input(self):
        """More than 11 digits should be rejected."""
        proc = self._run(b"1234567890123\n")
        self.assertEqual(proc.returncode, 1)

    def test_very_long_input_buffer_truncation(self):
        """Input far exceeding the 64-byte buffer must be rejected (exit 1)."""
        long_input = b"9" * 5000 + b"\n"
        proc = self._run(long_input)
        self.assertEqual(proc.returncode, 1,
                         f"Expected exit 1 for very long input, got {proc.returncode}")

    def test_non_digit_input(self):
        """Non-digit characters should be rejected."""
        proc = self._run(b"12345abcde0\n")
        self.assertEqual(proc.returncode, 1)

    def test_eof(self):
        """Empty input (immediate EOF) must be rejected with exit code 1."""
        proc = self._run(b"")
        self.assertEqual(proc.returncode, 1)

    def test_embedded_nul_rejected(self):
        """A valid CPF prefix followed by an embedded NUL and extra bytes must be rejected.

        This exercises the fix for the fgets/strlen vulnerability where a NUL
        byte from user input would cause strlen to stop early, making the CLI
        accept an 11-byte-looking string that actually contained more data.
        """
        cpf = _generate_valid_cpf("123456789")
        # Build: valid CPF + NUL byte + extra garbage bytes + newline
        payload = cpf.encode() + b"\x00" + b"EXTRA" + b"\n"
        proc = self._run(payload)
        self.assertEqual(proc.returncode, 1,
                         f"Expected exit 1 for embedded NUL input, got {proc.returncode}")


if __name__ == "__main__":
    unittest.main()
