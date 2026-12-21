"""Privacy gate for client fixture files.

Walks only toUNASP/GHS/Gravar/arquivos/Clientes/**/*.txt and fails if it
finds real PII patterns (non-synthetic CPF, email addresses).  Also verifies
that expected synthetic values exist and that the Tudo/ directory contains
exactly one .txt fixture with a synthetic name.
"""

import os
import re
import tempfile
import unittest
from unittest import mock


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _fixture_root():
    """Return absolute path to the client fixtures directory."""
    # tests/ is at repo root; fixtures are under toUNASP/GHS/Gravar/arquivos/Clientes
    here = os.path.dirname(os.path.abspath(__file__))
    repo_root = os.path.dirname(here)
    return os.path.join(repo_root, "toUNASP", "GHS", "Gravar", "arquivos", "Clientes")


def _read_fixture_safe(abs_path):
    """Read a fixture without echoing its path or content when access fails.

    Catches OSError and UnicodeError to prevent leaking filesystem paths or
    malformed content in exception messages.
    """
    try:
        with open(abs_path, "r", encoding="ascii") as fh:
            return fh.read()
    except (OSError, UnicodeError):
        raise RuntimeError("Fixture read failed; path and content withheld.") from None


def _listdir_fixture_safe(abs_path):
    """List a fixture directory without exposing its path on failure."""
    try:
        return os.listdir(abs_path)
    except OSError:
        raise RuntimeError("Fixture directory listing failed; path withheld.") from None


def _raise_fixture_walk_error(_error):
    """Fail closed if os.walk cannot inspect any fixture directory."""
    raise RuntimeError("Fixture traversal failed; path and content withheld.") from None


def _walk_txt_fixtures(root):
    """Yield (relative_path, absolute_path) for every .txt file under root."""
    for dirpath, _dirnames, filenames in os.walk(
        root, onerror=_raise_fixture_walk_error
    ):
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
            raise RuntimeError("Required fixture directory is missing; privacy checks cannot run.")

        # Collect all .txt fixtures (relative paths and contents)
        self.fixtures = {}  # rel_path -> content string
        for rel, abs_path in _walk_txt_fixtures(self.root):
            self.fixtures[rel] = _read_fixture_safe(abs_path)

    def test_tudo_contains_exactly_one_synthetic_fixture(self):
        """Tudo/ must contain one .txt file with an approved synthetic name."""
        tudo_dir = os.path.join(self.root, "Tudo")
        self.assertTrue(
            os.path.isdir(tudo_dir),
            msg="Required Tudo fixture directory is missing.",
        )

        tudo_txt_files = [
            name for name in _listdir_fixture_safe(tudo_dir) if name.endswith(".txt")
        ]
        self.assertEqual(
            len(tudo_txt_files),
            1,
            msg=f"Expected exactly one .txt fixture in Tudo/; found {len(tudo_txt_files)}.",
        )
        self.assertTrue(
            _is_synthetic_name(tudo_txt_files[0]),
            msg="The Tudo fixture filename does not match an approved synthetic pattern.",
        )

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
                msg=f"Detected {len(matches)} email-like value(s); fixture data and paths are withheld.",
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
                        "Detected non-synthetic CPF-like data; fixture data and paths are withheld."
                    )

            # Check plain 11-digit form
            for match in cpf_plain_re.finditer(content):
                digits = match.group()
                if not _is_synthetic_cpf(digits):
                    self.fail(
                        "Detected non-synthetic CPF-like data; fixture data and paths are withheld."
                    )

    def test_all_expected_paths_are_synthetic(self):
        """All expected fixture paths must exist and have synthetic basenames."""
        expected = [
            "Cod/CODs.txt",
            "Cod/123.txt",
            "Dados/Nomes.txt",
            "Dados/RG_Cpf.txt",
            "RG_Cpf.txt",
            os.path.join("Tudo", "Cliente Sintetico.txt"),
        ]

        for exp in expected:
            self.assertTrue(
                exp in self.fixtures,
                msg="A required fixture path is missing; paths are withheld.",
            )

            # Extract the basename and verify it's synthetic or generic
            basename = os.path.basename(exp)
            # Generic patterns: pure numbers (123.txt), acronyms (CODs.txt, RG_Cpf.txt),
            # or names containing synthetic markers
            is_generic = (
                basename.replace(".txt", "").isdigit() or
                basename in ["CODs.txt", "Nomes.txt", "RG_Cpf.txt"] or
                _is_synthetic_name(basename)
            )
            self.assertTrue(
                is_generic,
                msg="A fixture path does not match an approved synthetic pattern; path withheld.",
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
            self.assertTrue(
                name in all_content,
                msg="A required synthetic name marker is missing; fixture content is withheld.",
            )

        # Synthetic CPF marker (Cpf: prefix followed by 11 same digits)
        self.assertTrue(
            re.search(r"Cpf:1{11}", all_content) is not None,
            msg="The synthetic CPF marker is missing; fixture content is withheld.",
        )

        # Synthetic RG marker (Rg: prefix followed by 9 same digits)
        self.assertTrue(
            re.search(r"Rg:9{9}", all_content) is not None,
            msg="The synthetic RG marker is missing; fixture content is withheld.",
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
            self.assertTrue(
                rel_path in self.fixtures,
                msg="A required fixture for record-count validation is missing; paths withheld.",
            )
            lines = [l for l in self.fixtures[rel_path].splitlines() if l.strip()]
            self.assertEqual(
                len(lines),
                expected_count,
                msg="A fixture has an unexpected number of non-empty records; path withheld. "
                    f"Expected {expected_count}, got {len(lines)}.",
            )

    # ------------------------------------------------------------------
    # Synthetic in-memory regression tests for failure message safety
    # ------------------------------------------------------------------

    def test_marker_failures_hide_fixture_content(self):
        """Missing CPF/RG marker failures must not leak fixture content."""
        sentinel = "SYNTHETIC_MARKER_SENTINEL"
        expected_names = "Cliente Sintetico\nTeste Cliente"
        contents_missing_cpf = f"{expected_names}\n{sentinel}\n"
        contents_missing_rg = f"{expected_names}\nCpf:{'1' * 11}\n{sentinel}\n"

        for case_name, content in (
            ("missing-cpf", contents_missing_cpf),
            ("missing-rg", contents_missing_rg),
        ):
            with self.subTest(case=case_name):
                self.fixtures = {"safe-synthetic.txt": content}
                with self.assertRaises(AssertionError) as error:
                    self.test_expected_synthetic_values_present()
                self.assertNotIn(sentinel, str(error.exception))

    def test_path_failure_hides_sentinel(self):
        """Missing paths and non-synthetic names must not be printed on failure."""
        sentinel = "SYNTHETIC_PATH_SENTINEL"
        self.fixtures = {f"{sentinel}.txt": "content"}

        with self.assertRaises(AssertionError) as error:
            self.test_all_expected_paths_are_synthetic()

        self.assertNotIn(sentinel, str(error.exception))

        filename_sentinel = "PATH_LEAK_SENTINEL"
        with tempfile.TemporaryDirectory() as temp_root:
            self.root = temp_root
            tudo_dir = os.path.join(temp_root, "Tudo")
            os.mkdir(tudo_dir)
            with open(
                os.path.join(tudo_dir, filename_sentinel + ".txt"),
                "w",
                encoding="ascii",
            ):
                pass

            with self.assertRaises(AssertionError) as filename_error:
                self.test_tudo_contains_exactly_one_synthetic_fixture()

            self.assertNotIn(filename_sentinel, str(filename_error.exception))

    def test_email_detection_failure_hides_sentinel(self):
        """Email detection failure must not include sentinel or fixture data."""
        sentinel = "SYNTHETIC_EMAIL_SENTINEL"
        self.fixtures = {"safe-synthetic.txt": f"{sentinel}@example.com"}

        with self.assertRaises(AssertionError) as error:
            self.test_no_email_addresses()

        self.assertNotIn(sentinel, str(error.exception))

    def test_fixture_read_error_hides_temp_path(self):
        """A failed fixture read must not leak the temporary path in exception text."""
        with tempfile.TemporaryDirectory() as temp_root:
            bad_file = os.path.join(temp_root, "nonexistent-fixture.txt")

            with self.assertRaises(RuntimeError) as error:
                _read_fixture_safe(bad_file)

            # Verify the temp path is absent from the generic exception text
            self.assertNotIn(temp_root, str(error.exception))

            with mock.patch(
                __name__ + ".os.listdir",
                side_effect=OSError(f"synthetic listing failure: {temp_root}"),
            ):
                with self.assertRaises(RuntimeError) as listing_error:
                    _listdir_fixture_safe(temp_root)
                self.assertNotIn(temp_root, str(listing_error.exception))

            with self.assertRaises(RuntimeError) as traversal_error:
                _raise_fixture_walk_error(
                    OSError(f"synthetic traversal failure: {temp_root}")
                )
            self.assertNotIn(temp_root, str(traversal_error.exception))

    def test_failure_message_hides_fixture_content(self):
        """Expected-value failures must not include the aggregated fixture text."""
        sentinel = "SYNTHETIC_PRIVACY_TEST_SENTINEL"
        self.fixtures = {"safe-synthetic.txt": sentinel}

        with self.assertRaises(AssertionError) as error:
            self.test_expected_synthetic_values_present()

        self.assertNotIn(sentinel, str(error.exception))

    def test_missing_fixture_root_fails_privacy_gate(self):
        """A missing fixture tree must fail instead of skipping all privacy tests."""
        with tempfile.TemporaryDirectory() as temp_root:
            missing_root = os.path.join(temp_root, "missing-fixtures")
            case = ClientFixturesPrivacyTest("test_no_email_addresses")
            with mock.patch(__name__ + "._fixture_root", return_value=missing_root):
                with self.assertRaisesRegex(RuntimeError, "Required fixture directory"):
                    case.setUp()


if __name__ == "__main__":
    unittest.main()
