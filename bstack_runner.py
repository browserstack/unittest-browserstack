import unittest

# Entry point for the BrowserStack SDK generic-Python runner:
#   browserstack-sdk python bstack_runner.py
# The SDK forks one process per platform listed in browserstack.yml and runs
# the discovered unittest suite in each (one BrowserStack session per platform).
if __name__ == "__main__":
    suite = unittest.TestLoader().discover("tests", pattern="bstack_*_test.py")
    unittest.TextTestRunner(verbosity=2).run(suite)
