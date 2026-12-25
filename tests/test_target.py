import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("check_target", ROOT / "tools" / "check_target.py")
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


class TargetMetadataTests(unittest.TestCase):
    def test_repository_target_metadata_is_valid(self):
        self.assertEqual(MODULE.validate_target(MODULE.load_target()), [])

    def test_wrong_device_is_rejected(self):
        target = MODULE.load_target()
        target["hardware_target"]["name"] = "Different device"
        self.assertIn("unexpected hardware target", MODULE.validate_target(target))

    def test_unverified_boot_claim_is_rejected(self):
        target = MODULE.load_target()
        target["project_state"]["bootable"] = True
        self.assertIn("bootable must remain false until verified", MODULE.validate_target(target))


if __name__ == "__main__":
    unittest.main()
