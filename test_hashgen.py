import os
import subprocess
import unittest
import hashlib
import glob

class TestHashGen(unittest.TestCase):
    def setUp(self):
        # Create a test file
        self.test_filename = "test_target_file.txt"
        with open(self.test_filename, "wb") as f:
            f.write(b"Hello, world!")
            
    def tearDown(self):
        if os.path.exists(self.test_filename):
            os.remove(self.test_filename)
        # Remove any metadata files generated
        for meta_file in glob.glob("test_target_file_metadata*.txt"):
            os.remove(meta_file)

    def test_hashing_and_metadata(self):
        # Expected hash for "Hello, world!"
        expected_hash = hashlib.sha256(b"Hello, world!").hexdigest()
        
        # Run the script and feed the filename to stdin
        result = subprocess.run(
            ["python3", "hashgen.py"],
            input=f"{self.test_filename}\n",
            text=True,
            capture_output=True,
            check=True
        )
        
        # Check output contains the hash
        self.assertIn(expected_hash, result.stdout)
        
        # Check if metadata file was created
        self.assertTrue(os.path.exists("test_target_file_metadata.txt"))
        
        # Check metadata content
        with open("test_target_file_metadata.txt", "r") as f:
            content = f.read()
            self.assertIn(expected_hash, content)
            self.assertIn(self.test_filename, content)
            
    def test_file_not_found(self):
        result = subprocess.run(
            ["python3", "hashgen.py"],
            input="non_existent_file.txt\n",
            text=True,
            capture_output=True,
            check=True
        )
        self.assertIn("not found", result.stdout)

if __name__ == '__main__':
    unittest.main()
