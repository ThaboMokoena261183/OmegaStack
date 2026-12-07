# test_omegastack.py
"""
Tests for OmegaStack module.
"""

import unittest
from omegastack import OmegaStack

class TestOmegaStack(unittest.TestCase):
    """Test cases for OmegaStack class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = OmegaStack()
        self.assertIsInstance(instance, OmegaStack)
        
    def test_run_method(self):
        """Test the run method."""
        instance = OmegaStack()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
