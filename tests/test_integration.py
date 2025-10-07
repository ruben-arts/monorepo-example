"""
Integration tests for the monorepo
"""

import pytest


def test_workspace_environment():
    """Test that we can import packages in the workspace"""
    try:
        # This would work once package_b is built/installed in develop mode
        from package_b import process_data
        result = process_data([1, 2, 3])
        assert 'mean' in result
    except ImportError:
        # This is expected until pixi install is run
        pytest.skip("Package not yet installed in development environment")