import subprocess, sys, unittest
from pathlib import Path

class T(unittest.TestCase):
    def test_cap(self):
        r = subprocess.run([sys.executable, "retry-math.py", "5", "60", "90"], capture_output=True, text=True, cwd=Path(__file__).parent)
        self.assertEqual(r.returncode, 0)
        self.assertIn("tries: 5", r.stdout)
        self.assertIn("waits: 60,90,90,90", r.stdout)
        self.assertIn("longest: 90", r.stdout)
        self.assertIn("total: 330", r.stdout)

if __name__ == "__main__":
    unittest.main()
