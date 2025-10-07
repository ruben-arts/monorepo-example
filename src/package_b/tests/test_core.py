"""
Tests for package_b core functionality
"""

import pytest
from package_b.core import process_data


def test_process_data():
    """Test the process_data function"""
    test_data = [1, 2, 3, 4, 5]
    result = process_data(test_data)
    
    assert 'mean' in result
    assert 'std' in result
    assert 'median' in result
    assert result['mean'] == 3.0
    assert result['median'] == 3.0