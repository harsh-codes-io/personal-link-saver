from main import generate_id
from main import is_valid_url
from main import delete_link
import pytest


#sample test
def test_addition():
    result = 5 + 5
    assert result == 10

# using assert - conditon 1
def test_generate_id_empty_list():
    links = []

    result = generate_id(links)

    assert result == 1

# using assert - conditon 2
def test_generate_id_sequential():
    links = [
    {"id": 1, "title": "Python"},
    {"id": 2, "title": "FastAPI"},
    {"id": 3, "title": "PostgreSQL"}
]

    result = generate_id(links)

    assert result == 4

# using assert - conditon 3
def test_generate_id_after_deletion():
    links = [
    {"id": 1, "title": "Python"},
    {"id": 3, "title": "PostgreSQL"}
]

    result = generate_id(links)

    assert result == 4

#we can use pytest.mark.parametrize - so that we do not need to make different () for different condition
#pytest.mark.parametrize allow us to provide multiple input and expected value and pass it to the test()

@pytest.mark.parametrize(
    "links,expected",
    [
        ([], 1),
        ([{"id": 1}, {"id": 2}, {"id": 3}], 4),
        ([{"id": 1}, {"id": 3}], 4),
        ([{"id": 5}, {"id": 2}, {"id": 8}], 9)
    ]
)
def test_generate_id(links, expected):
    assert generate_id(links) == expected


#creating test inputs
@pytest.fixture
def sample_links():
    return [
    {"id": 1, "title": "Python"},
    {"id": 2, "title": "FastAPI"}
]

def test_link_count(sample_links):
    assert len(sample_links) == 2

@pytest.mark.parametrize(
    "url,expected",
    [
        ("https://google.com",True),
        ("http://example.com",True),
        ("www.google.com",False),
        ("hello",False),
        ("https://",False)
    ]
)
def test_is_valid_url(url,expected):
    assert is_valid_url(url) == expected 



def test_delete_link(monkeypatch):

    # Sample test data
    links = [
        {"id": 1, "title": "Python"},
        {"id": 2, "title": "FastAPI"},
        {"id": 3, "title": "PostgreSQL"}
    ]

    # Simulate user entering ID 2
    monkeypatch.setattr("builtins.input", lambda _: "2")

    # Prevent actual JSON file modification
    monkeypatch.setattr("main.save_links", lambda links: None)

    # Call the actual application function
    delete_link(links)

    # Verify that ID 2 was deleted
    assert [link["id"] for link in links] == [1, 3]

def test_delete_link_not_found(monkeypatch):
    links = [
        {"id": 1, "title": "Python"},
        {"id": 2, "title": "FastAPI"},
        {"id": 3, "title": "PostgreSQL"}
    ]

    monkeypatch.setattr("builtins.input", lambda _: "10")
    monkeypatch.setattr("main.save_links", lambda links: None)
    #We dont actually need this patch for save_links as when id not available it is not going to modify the json file but keeping it will be harmless

    delete_link(links)

    assert [link["id"] for link in links] == [1, 2, 3]




