
from datetime import datetime, timezone

MESSAGES = [
    (
        "A fresh cup, a new idea, and another day of building something awesome.",
        "Building AI magic ✨"
    ),
    (
        "Central Perk is open! Time to turn curiosity into code.",
        "Debugging with coffee ☕"
    ),
    (
        "Six friends, endless conversations, and one developer chasing big ideas.",
        "Learning something new 🚀"
    ),
    (
        "Today's plan: coffee, creativity, and a little bit of AI.",
        "Experimenting with LLMs 🤖"
    ),
    (
        "Every great application starts with one curious mind and a blank editor.",
        "Shipping ideas 💻"
    ),
    (
        "Take a coffee break, think differently, and build something meaningful.",
        "Full-stack mode activated ⚡"
    ),
    (
        "Another day, another opportunity to make technology a little more magical.",
        "Creating with AI 💜"
    ),
]

readme_path = "README.md"

with open(readme_path, "r", encoding="utf-8") as file:
    content = file.read()

start_marker = "<!-- CENTRAL-PERK-START -->"
end_marker = "<!-- CENTRAL-PERK-END -->"

if start_marker not in content or end_marker not in content:
    raise ValueError("Central Perk markers were not found in README.md")

today = datetime.now(timezone.utc).date()
message, mood = MESSAGES[today.toordinal() % len(MESSAGES)]

updated_section = f"""<!-- CENTRAL-PERK-START -->
<h2 align="center">☕ A Day at Central Perk</h2>

<p align="center">
  <b>Today's Central Perk Vibe</b>
</p>

<p align="center">{message}</p>

<p align="center">✨ Developer mood: {mood}</p>

<p align="center">
  <sub>Last brewed: {today.strftime("%B %d, %Y")}</sub>
</p>
<!-- CENTRAL-PERK-END -->"""

before, remainder = content.split(start_marker, 1)
_, after = remainder.split(end_marker, 1)

updated_content = before + updated_section + after

with open(readme_path, "w", encoding="utf-8") as file:
    file.write(updated_content)

print(f"Central Perk README updated for {today}!")
