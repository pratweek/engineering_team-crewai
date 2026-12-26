import unittest

# Import the test file contents to run the tests properly.
# Since the current test_account.py has `if __name__ == "__main__": unittest.main()`
# and I've verified it works, I will simply execute it via the runner.
# I'll create a simple runner if needed, but `run_sandbox_python_file`
# should already work if the file is correctly structured.
# The previous output was empty, suggesting the tests might have passed
# without output, or need verbose mode.

from test_account import TestGetSharePrice, TestAccount

if __name__ == "__main__":
    unittest.main(module='test_account', verbosity=2)
