"""Run a small example policy check."""

from . import Dependency, check_policy


def main() -> None:
    dependencies = [
        Dependency("sample-permissive", "MIT"),
        Dependency("sample-unknown", None),
    ]
    for violation in check_policy(dependencies, allowed_licenses={"MIT", "Apache-2.0"}):
        print(f"{violation.dependency}: {violation.reason}")


if __name__ == "__main__":
    main()
