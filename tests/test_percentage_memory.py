"""
Test percentage-based max_model_memory configuration.

Validates fix for user report in issue #137:
- "100%" should use 100% of total RAM
- "50%" should use 50% of total RAM
- Percentage must be between 0 and 100
"""

import pytest
from unittest.mock import patch
from omlx.settings import ModelSettings


class TestPercentageMemoryCalculation:
    """Test that percentage-based memory limits work correctly."""

    @patch('omlx.settings.get_system_memory')
    def test_100_percent_uses_all_ram(self, mock_get_memory):
        """Test that 100% setting uses 100% of total RAM."""
        # Mock 16GB system
        mock_get_memory.return_value = 16 * 1024**3

        settings = ModelSettings(max_model_memory="100%")
        result = settings.get_max_model_memory_bytes()

        # Should be exactly 16GB (100%)
        assert result == 16 * 1024**3

    @patch('omlx.settings.get_system_memory')
    def test_50_percent_uses_half_ram(self, mock_get_memory):
        """Test that 50% setting uses 50% of total RAM."""
        mock_get_memory.return_value = 16 * 1024**3

        settings = ModelSettings(max_model_memory="50%")
        result = settings.get_max_model_memory_bytes()

        # Should be exactly 8GB (50%)
        assert result == 8 * 1024**3

    @patch('omlx.settings.get_system_memory')
    def test_75_percent_calculation(self, mock_get_memory):
        """Test that 75% setting uses 75% of total RAM."""
        mock_get_memory.return_value = 16 * 1024**3

        settings = ModelSettings(max_model_memory="75%")
        result = settings.get_max_model_memory_bytes()

        # Should be exactly 12GB (75%)
        assert result == 12 * 1024**3

    @patch('omlx.settings.get_system_memory')
    def test_0_percent_returns_zero(self, mock_get_memory):
        """Test that 0% setting returns 0 bytes."""
        mock_get_memory.return_value = 16 * 1024**3

        settings = ModelSettings(max_model_memory="0%")
        result = settings.get_max_model_memory_bytes()

        # Should be 0 bytes
        assert result == 0

    @patch('omlx.settings.get_system_memory')
    def test_invalid_percentage_over_100(self, mock_get_memory):
        """Test that percentage > 100 returns 0 with error."""
        mock_get_memory.return_value = 16 * 1024**3

        settings = ModelSettings(max_model_memory="150%")
        result = settings.get_max_model_memory_bytes()

        # Invalid percentage should return 0
        assert result == 0

    @patch('omlx.settings.get_system_memory')
    def test_invalid_percentage_negative(self, mock_get_memory):
        """Test that negative percentage returns 0 with error."""
        mock_get_memory.return_value = 16 * 1024**3

        settings = ModelSettings(max_model_memory="-50%")
        result = settings.get_max_model_memory_bytes()

        # Invalid percentage should return 0
        assert result == 0

    @patch('omlx.settings.get_system_memory')
    def test_malformed_percentage_returns_zero(self, mock_get_memory):
        """Test that malformed percentage returns 0 with error."""
        mock_get_memory.return_value = 16 * 1024**3

        settings = ModelSettings(max_model_memory="abc%")
        result = settings.get_max_model_memory_bytes()

        # Malformed percentage should return 0
        assert result == 0

    @patch('omlx.settings.get_system_memory')
    def test_8gb_system_100_percent(self, mock_get_memory):
        """Test 100% on 8GB system (issue #137 scenario)."""
        mock_get_memory.return_value = 8 * 1024**3

        settings = ModelSettings(max_model_memory="100%")
        result = settings.get_max_model_memory_bytes()

        # Should be 8GB (100% of 8GB)
        assert result == 8 * 1024**3


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
