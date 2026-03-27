import pytest
from makedown.toc import Heading, parse_headings


def test_empty_document():
    assert parse_headings("") == []


def test_no_headings():
    doc = "Just some plain text\nwith no headings here."
    assert parse_headings(doc) == []


def test_single_heading():
    doc = "# Title"
    result = parse_headings(doc)
    assert len(result) == 1
    assert result[0].level == 1
    assert result[0].text == "Title"
    assert result[0].line_number == 1
    assert result[0].children == []


def test_multiple_top_level_headings():
    doc = "# First\n# Second\n# Third"
    result = parse_headings(doc)
    assert len(result) == 3
    assert [h.text for h in result] == ["First", "Second", "Third"]


def test_nested_headings():
    doc = "# Chapter\n## Section\n### Subsection"
    result = parse_headings(doc)
    assert len(result) == 1
    chapter = result[0]
    assert chapter.text == "Chapter"
    assert len(chapter.children) == 1
    section = chapter.children[0]
    assert section.text == "Section"
    assert len(section.children) == 1
    assert section.children[0].text == "Subsection"


def test_sibling_sections():
    doc = "# Chapter\n## Section A\n## Section B"
    result = parse_headings(doc)
    assert len(result) == 1
    chapter = result[0]
    assert len(chapter.children) == 2
    assert chapter.children[0].text == "Section A"
    assert chapter.children[1].text == "Section B"


def test_non_heading_hash_lines():
    # A # not followed by a space is not a heading
    doc = "#not-a-heading\n# Real Heading"
    result = parse_headings(doc)
    assert len(result) == 1
    assert result[0].text == "Real Heading"


def test_line_numbers_are_tracked():
    doc = "Some text\n# Heading\nMore text\n## Sub"
    result = parse_headings(doc)
    assert result[0].line_number == 2
    assert result[0].children[0].line_number == 4


def test_heading_with_inline_content():
    doc = "# Title with **bold** and `code`"
    result = parse_headings(doc)
    assert result[0].text == "Title with **bold** and `code`"


def test_deep_nesting_then_return_to_top():
    doc = "# H1\n## H2\n### H3\n# H1 again"
    result = parse_headings(doc)
    assert len(result) == 2
    assert result[0].text == "H1"
    assert result[1].text == "H1 again"
    assert len(result[0].children) == 1


def test_skipped_heading_levels():
    # h1 directly followed by h3 (skipping h2)
    doc = "# Top\n### Deep"
    result = parse_headings(doc)
    assert len(result) == 1
    assert len(result[0].children) == 1
    assert result[0].children[0].level == 3


def test_repr():
    heading = Heading(level=2, text="My Section", line_number=5)
    assert repr(heading) == "  ## My Section (line 5)"
