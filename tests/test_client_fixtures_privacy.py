"""Privacy gate for client fixture files.

Walks only toUNASP/GHS/Gravar/arquivos/Clientes/**/*.txt and fails if it
finds real PII patterns (non-synthetic CPF, email addresses).  Also verifies
that expected synthetic values exist and that the Tudo/ directory contains
exactly one .txt fixture with a synthetic name.
"""

import os
import re
import unittest


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _fixture_root():
    """Return absolute path to the client fixtures directory."""
    # tests/ is at repo root; fixtures are under toUNASP/GHS/Gravar/arquivos/Clientes
    here = os.path.dirname(os.path.abspath(__file__))
    repo_root = os.path.dirname(here)
    return os.path.join(repo_root, "toUNASP", "GHS", "Gravar", "arquivos", "Clientes")


def _walk_txt_fixtures(root):
    """Yield (relative_path, absolute_path) for every .txt file under root."""
    for dirpath, _dirnames, filenames in os.walk(root):
        for fname in sorted(filenames):
            if fname.endswith(".txt"):
                abs_path = os.path.join(dirpath, fname)
                rel_path = os.path.relpath(abs_path, root)
                yield rel_path, abs_path


def _is_synthetic_cpf(digits_only: str) -> bool:
    """Return True when an 11-digit string is obviously synthetic.

    Synthetic patterns we accept:
      - all digits identical (e.g. 11111111111, 99999999999)
      - sequential ascending (e.g. 12345678901 -- not used but safe to allow)
    """
    if len(set(digits_only)) == 1:
        return True
    # Allow strictly ascending sequences like 01234567890
    if all(int(digits_only[i]) + 1 == int(digits_only[i + 1])
           for i in range(len(digits_only) - 1)):
        return True
    return False


def _is_synthetic_name(name: str) -> bool:
    """Return True when a name string appears to be synthetic.

    Synthetic patterns we accept:
      - contains 'Sintetico' or 'Teste' (case-insensitive)
      - contains only generic placeholder words
    """
    lower = name.lower()
    synthetic_markers = ["sintetico", "teste", "test", "synthetic", "dummy", "fake"]
    return any(marker in lower for marker in synthetic_markers)


# ---------------------------------------------------------------------------
# Test class
# ---------------------------------------------------------------------------

class ClientFixturesPrivacyTest(unittest.TestCase):
    """Automated privacy gate for client fixture tree."""

    def setUp(self):
        self.root = _fixture_root()
        if not os.path.isdir(self.root):
            self.skipTest(f"Fixture directory not found: {self.root}")

        # Collect all .txt fixtures (relative paths and contents)
        self.fixtures = {}  # rel_path -> content string
        for rel, abs_path in _walk_txt_fixtures(self.root):
            with open(abs_path, "r", encoding="ascii") as fh:
                self.fixtures[rel] = fh.read()

    # ------------------------------------------------------------------
    # Negative checks: FAIL if real PII is found
    # ------------------------------------------------------------------

    def test_no_email_addresses(self):
        """No fixture should contain an email address."""
        email_re = re.compile(
            r"[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}"
        )
        for rel_path, content in self.fixtures.items():
            matches = email_re.findall(content)
            self.assertEqual(
                len(matches), 0,
                msg=f"Found {len(matches)} email(s) in fixture: {rel_path}",
            )

    def test_no_real_cpf(self):
        """No fixture should contain a non-synthetic CPF (11 digits).

        Checks both punctuated (XXX.XXX.XXX-XX) and plain (XXXXXXXXXXX) forms.
        Synthetic values (all same digit, ascending sequences) are allowed.
        """
        # Punctuated CPF: 000.000.000-00 or 000.000.000.00
        cpf_punct_re = re.compile(r"\d{3}\.\d{3}\.\d{3}[-\.]\d{2}")
        # Plain 11-digit CPF (not part of a longer number)
        cpf_plain_re = re.compile(r"(?<!\d)\d{11}(?!\d)")

        for rel_path, content in self.fixtures.items():
            # Check punctuated form
            for match in cpf_punct_re.finditer(content):
                digits_only = re.sub(r"[^\d]", "", match.group())
                if not _is_synthetic_cpf(digits_only):
                    self.fail(
                        f"Found non-synthetic punctuated CPF in fixture: {rel_path}"
                    )

            # Check plain 11-digit form
            for match in cpf_plain_re.finditer(content):
                digits = match.group()
                if not _is_synthetic_cpf(digits):
                    self.fail(
                        f"Found non-synthetic plain CPF ({digits[0]}***) in fixture: {rel_path}"
                    )

    # ------------------------------------------------------------------
    # Structural checks: verify Tudo/ contains exactly one synthetic fixture
    # ------------------------------------------------------------------

    def test_tudo_contains_exactly_one_synthetic_fixture(self):
        """The Tudo/ directory must contain exactly one .txt file with a synthetic name."""
        tudo_dir = os.path.join(self.root, "Tudo")
        self.assertTrue(
            os.path.isdir(tudo_dir),
            msg=f"Tudo directory not found: {tudo_dir}",
        )

        # Collect all .txt files in Tudo/ (non-recursive, as per structure)
        tudo_txt_files = []
        for fname in sorted(os.listdir(tudo_dir)):
            if fname.endswith(".txt"):
                tudo_txt_files.append(fname)

        self.assertEqual(
            len(tudo_txt_files), 1,
            msg=f"Expected exactly 1 .txt file in Tudo/, found {len(tudo_txt_files)}: {tudo_txt_files}",
        )

        # Verify the filename is synthetic
        fixture_name = tudo_txt_files[0]
        self.assertTrue(
            _is_synthetic_name(fixture_name),
            msg=f"Fixture filename does not appear synthetic: {fixture_name}",
        )

    def test_all_expected_paths_are_synthetic(self):
        """All expected fixture paths must reference synthetic names or generic codes."""
        expected_paths = [
            "Cod/CODs.txt",
            "Cod/123.txt",
            "Dados/Nomes.txt",
            "Dados/RG_Cpf.txt",
            "RG_Cpf.txt",
            os.path.join("Tudo", "Cliente Sintetico.txt"),
        ]

        for expected in expected_paths:
            self.assertIn(
                expected,
                self.fixtures,
                msg=f"Expected fixture file missing: {expected}",
            )

            # Extract the basename and verify it's synthetic or generic
            basename = os.path.basename(expected)
            # Generic patterns: pure numbers (123.txt), acronyms (CODs.txt, RG_Cpf.txt),
            # or names containing synthetic markers
            is_generic = (
                basename.replace(".txt", "").isdigit() or
                basename in ["CODs.txt", "Nomes.txt", "RG_Cpf.txt"] or
                _is_synthetic_name(basename)
            )
            self.assertTrue(
                is_generic,
                msg=f"Fixture path does not appear synthetic or generic: {expected}",
            )

    # ------------------------------------------------------------------
    # Positive checks: PASS only if expected synthetic data exists
    # ------------------------------------------------------------------

    def test_expected_synthetic_values_present(self):
        """At least one fixture should contain the synthetic name and CPF/RG markers."""
        # Synthetic names we expect somewhere in the tree
        expected_names = ["Cliente Sintetico", "Teste Cliente"]
        all_content = "\n".join(self.fixtures.values())

        for name in expected_names:
            self.assertIn(
                name,
                all_content,
                msg=f"Expected synthetic name not found anywhere in fixtures: {name}",
            )

        # Synthetic CPF marker (Cpf: prefix followed by 11 same digits)
        self.assertRegex(
            all_content,
            r"Cpf:1{11}",
            msg="No synthetic CPF field (Cpf:11111111111) found in fixtures",
        )

        # Synthetic RG marker (Rg: prefix followed by 9 same digits)
        self.assertRegex(
            all_content,
            r"Rg:9{9}",
            msg="No synthetic RG field (Rg:999999999) found in fixtures",
        )

    def test_record_counts_preserved(self):
        """Verify that record counts match expected values from sanitization."""
        # Each fixture's non-empty line count should be stable
        expected_line_counts = {
            "Cod/CODs.txt": 4,       # 1,2,3,123 (numeric codes)
            "Cod/123.txt": 4,         # name + cpf + rg + cpf
            "Dados/Nomes.txt": 3,     # 3 names
            "Dados/RG_Cpf.txt": 7,    # 7 lines (rg/cpf pairs with trailing spaces)
            "RG_Cpf.txt": 2,          # rg + cpf
            os.path.join("Tudo", "Cliente Sintetico.txt"): 5,  # code+name+cpf+rg+cpf
        }

        for rel_path, expected_count in expected_line_counts.items():
            self.assertIn(rel_path, self.fixtures)
            lines = [l for l in self.fixtures[rel_path].splitlines() if l.strip()]
            self.assertEqual(
                len(lines),
                expected_count,
                msg=f"Record count mismatch in {rel_path}: "
                    f"expected {expected_count}, got {len(lines)}",
            )


if __name__ == "__main__":
    unittest.main()
