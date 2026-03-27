from dataclasses import dataclass, field


@dataclass
class Heading:
    level: int
    text: str
    line_number: int
    children: list["Heading"] = field(default_factory=list)

    def __repr__(self) -> str:
        indent = "  " * (self.level - 1)
        return f"{indent}{'#' * self.level} {self.text} (line {self.line_number})"


def parse_headings(document: str) -> list[Heading]:
    """Parse a markdown document and return a nested list of top-level headings."""
    roots: list[Heading] = []
    stack: list[Heading] = []

    for line_number, line in enumerate(document.splitlines(), start=1):
        if not line.startswith("#"):
            continue

        # Count leading # characters
        level = 0
        for ch in line:
            if ch == "#":
                level += 1
            else:
                break

        # Must be followed by a space (or end of line) to be a heading
        if len(line) > level and line[level] != " ":
            continue

        text = line[level:].strip()
        heading = Heading(level=level, text=text, line_number=line_number)

        # Pop stack until we find a parent of lower level
        while stack and stack[-1].level >= level:
            stack.pop()

        if stack:
            stack[-1].children.append(heading)
        else:
            roots.append(heading)

        stack.append(heading)

    return roots
