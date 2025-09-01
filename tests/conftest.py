import pytest
import tempfile
import os
from unittest.mock import Mock, patch
from pathlib import Path


@pytest.fixture
def temp_dir():
    """Create a temporary directory for tests."""
    with tempfile.TemporaryDirectory() as tmpdir:
        yield Path(tmpdir)


@pytest.fixture
def temp_file(temp_dir):
    """Create a temporary file for tests."""
    temp_file = temp_dir / "test_file.txt"
    temp_file.write_text("test content")
    return temp_file


@pytest.fixture
def mock_env():
    """Mock environment variables for tests."""
    with patch.dict(os.environ, {'CACHE_PATH': '/tmp/test_cache'}, clear=False):
        yield


@pytest.fixture
def mock_network_response():
    """Mock network response for testing web scraping."""
    return '''
    <html>
        <body>
            <table>
                <tbody>
                    <tr>
                        <td></td>
                        <td></td>
                        <td><a href="/wiki/test">Test City</a></td>
                        <td>Test Subject</td>
                        <td>Test District</td>
                        <td data-sort-value="100000">100,000</td>
                        <td></td>
                        <td></td>
                        <td></td>
                    </tr>
                </tbody>
            </table>
        </body>
    </html>
    '''


@pytest.fixture
def mock_coords_response():
    """Mock coordinates response for testing coordinate extraction."""
    return '''
    <html>
        <body>
            <span class="coordinates">
                <a class="mw-kartographer-maplink" data-lat="55.7558" data-lon="37.6176">Coordinates</a>
            </span>
        </body>
    </html>
    '''


@pytest.fixture
def sample_city_data():
    """Sample city data for testing."""
    return {
        'name': 'Moscow',
        'subject': 'Moscow City',
        'district': 'Central',
        'population': 12506468,
        'coords': {'lat': '55.7558', 'lon': '37.6176'}
    }


@pytest.fixture
def sample_cities_list():
    """Sample list of cities for testing."""
    return [
        {
            'name': 'Moscow',
            'subject': 'Moscow City',
            'district': 'Central',
            'population': 12506468,
            'coords': {'lat': '55.7558', 'lon': '37.6176'}
        },
        {
            'name': 'Saint Petersburg',
            'subject': 'Saint Petersburg',
            'district': 'Northwestern',
            'population': 5351935,
            'coords': {'lat': '59.9311', 'lon': '30.3609'}
        }
    ]


@pytest.fixture
def mock_cache():
    """Mock cache for testing."""
    cache_mock = Mock()
    cache_mock.get.return_value = None
    cache_mock.set.return_value = None
    return cache_mock


@pytest.fixture
def mock_network_manager():
    """Mock network manager for testing."""
    network_mock = Mock()
    return network_mock