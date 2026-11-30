import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools import web_search, read_webpage


def test_web_search():
    result = web_search("Python programming")

    assert isinstance(result, list), "Search should return a list"
    assert len(result) > 0, "Search should return results"

    print("PASS: Web search test")


def test_read_webpage():
    result = read_webpage("https://example.com")

    assert isinstance(result, str), "Webpage reader should return text"
    assert "Example Domain" in result, "Expected webpage text not found"

    print("PASS: Webpage reading test")


def test_invalid_webpage():
    result = read_webpage("https://invalid.example")

    assert result.startswith("Could not read webpage:"), (
        "Invalid webpage should return an error message"
    )

    print("PASS: Webpage failure handling test")


if __name__ == "__main__":
    test_web_search()
    test_read_webpage()
    test_invalid_webpage()

    print("\nAll tests completed.")
