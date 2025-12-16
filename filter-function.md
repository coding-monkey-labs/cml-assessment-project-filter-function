Here’s the same assessment formatted cleanly as Markdown, ready to drop into any text editor or GitHub README:
⸻

# Interview Programming Assessment

You are provided with two CSV files containing customer records (one small dataset ~10 rows, and one larger dataset ~100 rows).
Each row contains at least: customer_id, name, and salary.

🧩 Primary Task

Create a Python command-line program that:
	•	Accepts a file path to a CSV file as an argument.
	•	Reads and parses the CSV.
	•	Filters all customer records where salary > 10000, 
	•	Outputs the filtered result (printing or writing to a file is acceptable).

Also think what other Filters can be added ?
⸻

## 📝 Written Questions (Include in Submission)

### When submitting your solution, include short answers to the following:

1. How do you plan to read the CSV file?
Explain your choice (e.g., Python csv module, pandas, manual parsing, streaming vs full read).

2. Which data structure do you use to store the parsed rows?
Examples:
	•	List of dictionaries
	•	List of tuples
	•	Dataclasses
	•	Generators
	•	Pandas DataFrame

3. Which alternative data structures could be useful, and why?
Discuss trade-offs for options such as:
	•	Dictionary — O(1) lookup; good for indexing by customer ID
	•	Tuple — immutable record structure
	•	Set — fast deduplication
	•	Generator — memory-efficient streaming
	•	Heap / Priority Queue — if extended to top-N salary extraction
	•	Tree-based structures — if future tasks require sorted traversal
	•	DataFrame — advanced tabular filtering, vectorized ops

4. How do you handle edge/error cases?
Examples:
	•	Invalid file path
	•	Missing or malformed columns
	•	Non-numeric salary values
	•	Empty file
	•	Very large files (memory constraints)

⸻

⭐ Bonus
Add defensive coding, including:
	•	Input validation
	•	Meaningful error messages
	•	Graceful fallback behaviors
	•	Logging (optional)

⸻

📦 Submission Instructions
	•	Push your working solution to a GitHub repository.
	•	Include your answers to the questions above in a README.md file.

⸻

This Markdown is clean, portable, and interviewer-friendly. You can extend it later if you want a senior-level or algorithm-heavy version.