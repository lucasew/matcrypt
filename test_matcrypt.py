import unittest
import subprocess
import sys
import os

class TestMatcryptScript(unittest.TestCase):
    def test_usage(self):
        # Run matcrypt.py with no args, should print usage and fail (exit code 1)
        result = subprocess.run([sys.executable, 'matcrypt.py'], capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("matcrypt: criptografia matricial", result.stdout)

    def test_encrypt_decrypt(self):
        # python matcrypt.py enc 1 payload
        # Key '1' corresponds to a 1x1 matrix [[1]] which is identity for multiplication (mostly)
        payload = "hello world"
        cmd_enc = [sys.executable, 'matcrypt.py', 'enc', '1', payload]
        result_enc = subprocess.run(cmd_enc, capture_output=True, text=True)
        if result_enc.returncode != 0:
            print("Enc failed:", result_enc.stderr)
        self.assertEqual(result_enc.returncode, 0)
        encrypted = result_enc.stdout.strip()

        # matcrypt dec 1 <encrypted>
        cmd_dec = [sys.executable, 'matcrypt.py', 'dec', '1', encrypted]
        result_dec = subprocess.run(cmd_dec, capture_output=True, text=True)
        if result_dec.returncode != 0:
             print("Dec failed:", result_dec.stderr)
        self.assertEqual(result_dec.returncode, 0)
        decrypted = result_dec.stdout.strip()

        self.assertEqual(decrypted, payload)

if __name__ == '__main__':
    unittest.main()
