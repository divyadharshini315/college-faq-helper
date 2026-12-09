
from pathlib import Path


def read_faq(path):
    """Turn the FAQ file into a list of sections."""

    sections = []

    for line in Path(path).read_text(encoding="utf-8").splitlines():

        if line.startswith("## "):
            sections.append({
                "title": line[3:],
                "text": ""
            })

        elif sections and line.strip():
            old = sections[-1]["text"]
            sections[-1]["text"] = (old + " " + line).strip()

    return sections


# Read FAQ file
sections = read_faq("data/faq.md")


# Display all FAQ titles
for number, section in enumerate(sections, start=1):
    print(number, section["title"])


# Display first answer
print()

print("First answer:", sections[0]["text"])
