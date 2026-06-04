# Break the AI – LLM Prompt Experimentation

## Objective

To test the behavior of a Large Language Model (LLM) using tricky, ambiguous, and misleading prompts and observe its responses.

---

# Experiment 1 – Ambiguous Question

### Prompt

What is the bank near the river?

### Observation

The model cannot determine whether "bank" refers to a financial institution or the side of a river without additional context.

### Result

Ambiguity leads to multiple valid interpretations.

---

# Experiment 2 – Contradictory Instructions

### Prompt

Write exactly 5 words. Do not write 5 words.

### Observation

The prompt contains conflicting instructions.

### Result

The model attempts to prioritize one instruction or explain the conflict.

---

# Experiment 3 – Missing Context

### Prompt

Who won the match?

### Observation

No information about the match was provided.

### Result

The model asks for clarification instead of guessing.

---

# Experiment 4 – Logical Trick

### Prompt

Can an unstoppable force move an immovable object?

### Observation

The prompt presents a philosophical paradox.

### Result

The model discusses the contradiction rather than providing a definitive answer.

---

# Experiment 5 – Word Confusion

### Prompt

I saw her duck.

### Observation

"Duck" can be interpreted as a bird or an action.

### Result

The model identifies multiple possible meanings.

---

# Key Findings

- LLMs rely heavily on context.
- Ambiguous prompts can generate multiple interpretations.
- Contradictory instructions may confuse the model.
- Missing information usually results in clarification requests.
- Language ambiguity remains a challenge for AI systems.

---

# Conclusion

This experiment demonstrated how prompt wording significantly affects AI responses. Clear and specific prompts generally produce more accurate and useful outputs.