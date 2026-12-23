
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from organizer import organize_files


class TestOrganizer(unittest.TestCase):

    def test_organize_files(self):
        with TemporaryDirectory() as temp:
            folder = Path(temp)

            # Create sample files
            (folder / "photo.jpg").touch()
            (folder / "notes.pdf").touch()
            (folder / "script.py").touch()
            (folder / "unknown.xyz").touch()

            # Organize files
            organize_files(folder)

            # Check whether files moved correctly
            self.assertTrue((folder / "Images" / "photo.jpg").exists())
            self.assertTrue((folder / "Documents" / "notes.pdf").exists())
            self.assertTrue((folder / "Code" / "script.py").exists())
            self.assertTrue((folder / "Others" / "unknown.xyz").exists())


if __name__ == "__main__":
    unittest.main()
