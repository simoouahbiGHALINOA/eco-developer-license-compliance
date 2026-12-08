import unittest

from eco_developer_license_compliance import Dependency, check_policy


class CheckPolicyTests(unittest.TestCase):
    def test_reports_missing_and_unapproved_licenses(self) -> None:
        violations = check_policy(
            [Dependency("missing", None), Dependency("copyleft", "GPL-3.0-only")],
            allowed_licenses={"MIT"},
        )
        self.assertEqual([item.dependency for item in violations], ["missing", "copyleft"])

    def test_accepts_allowlisted_declaration(self) -> None:
        self.assertEqual(
            check_policy([Dependency("allowed", "MIT")], allowed_licenses={"MIT"}),
            [],
        )

    def test_rejects_duplicate_dependencies(self) -> None:
        with self.assertRaisesRegex(ValueError, "duplicate"):
            check_policy(
                [Dependency("same", "MIT"), Dependency("same", "MIT")],
                allowed_licenses={"MIT"},
            )


if __name__ == "__main__":
    unittest.main()
