from bs4 import BeautifulSoup

def test_example_title():
    html = "<html><head><title>Example Domain</title></head></html>"
    title = BeautifulSoup(html, "html.parser").title.string.strip()
    assert title == "Example Domain"
