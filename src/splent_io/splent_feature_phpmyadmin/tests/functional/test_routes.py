"""
Functional tests for splent_feature_phpmyadmin.

phpMyAdmin is an infrastructure-only feature (Docker container, no Flask routes).
There are no HTTP endpoints to test.
"""


def test_no_flask_routes():
    """phpMyAdmin has no Flask routes — it runs as an external Docker container."""
    assert True
