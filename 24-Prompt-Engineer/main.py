print("\n===== PROMPT ENGINEERING SHOWCASE =====\n")

examples = [
    {
        "task": "Resume Creation",
        "weak": "Write my resume.",
        "strong": """Create a professional one-page resume for a Computer Science student
with skills in Python, Machine Learning, Cloud Computing, and NLP.
Include education, projects, certifications, technical skills,
and achievements in ATS-friendly format."""
    },

    {
        "task": "Business Idea",
        "weak": "Give me a business idea.",
        "strong": """Suggest 5 AI-based startup ideas for college students.
For each idea provide:
1. Problem solved
2. Target audience
3. Revenue model
4. Required technologies
5. Estimated difficulty level."""
    },

    {
        "task": "Study Plan",
        "weak": "Make a study plan.",
        "strong": """Create a 30-day study plan for Machine Learning.
Assume beginner-level knowledge.
Include:
- Daily goals
- Practice tasks
- Project milestones
- Weekly revision schedule
Study time: 2 hours per day."""
    }
]

with open("prompts.txt", "w") as file:

    for i, example in enumerate(examples, start=1):

        print(f"\n{'='*50}")
        print(f"Task {i}: {example['task']}")
        print(f"{'='*50}")

        print("\nWEAK PROMPT:")
        print(example["weak"])

        print("\nSTRONG PROMPT:")
        print(example["strong"])

        file.write(f"\nTask {i}: {example['task']}\n")
        file.write("\nWEAK PROMPT:\n")
        file.write(example["weak"] + "\n")

        file.write("\nSTRONG PROMPT:\n")
        file.write(example["strong"] + "\n")

print("\nPrompts saved to prompts.txt")

print("\nKEY LEARNING:")
print("Specific prompts provide more accurate and useful AI responses.")