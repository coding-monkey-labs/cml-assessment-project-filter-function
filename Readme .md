## How the Filtering Works

In this program, we filter customers using **two criteria**:

#### Job Category Filter
- The user can specify a job category (e.g., `IT` or `FMCG`).
- Only customers whose `customer_job_category` matches the specified category are considered.
- If the user enters `ALL`, customers from all job categories are included.

#### Salary Filter
- The user can specify a minimum salary.
- Only customers whose `customer_salary` is greater than the specified amount are included.

#### How They Work Together
- Both filters are applied **at the same time**.
- A customer is included in the result **only if they match the job category AND their salary is above the minimum**.
- This ensures that the filtered list meets both criteria, giving accurate results based on the user’s input.


 ## Short Answers For The Questions
#### 1. How do you plan to read the CSV file?

- I used Python’s csv module with csv.DictReader to read the CSV file.
- It allows reading the file row by row as a dictionary, making it easy to access columns by name.
- Suitable for small to medium files.
- For very large files, a generator or streaming approach could be used to save memory.

#### 2.Which data structure do you use to store the parsed rows?

- I stored the filtered results in a list of strings (filtered_names).
- Simple and ordered, easy to append names and print them.

 #### 3.Which alternative data structures could be useful, and why?

##### Dictionary
- Fast O(1) lookup by customer ID
 -Useful for searching a specific customer quickly

- Trade-off: Uses more memory; not necessary for simple filtering

##### Tuple
- Immutable record structure
- Safe for storing fixed customer data

- Trade-off: Cannot modify once created

##### Set
- Fast deduplication of customer names
- Trade-off: Unordered, so CSV order is lost

##### Generator
- Memory-efficient; processes data one row at a time

- Trade-off: Cannot index or reuse data once iterated

##### Heap / Priority Queue
- Efficient for extracting top-N salaries

- Trade-off: More complex; not needed for basic filtering

##### Tree-based structures
- Allows sorted traversal and range queries

- Trade-off: Complex to implement; overkill for this task

##### DataFrame (pandas)
- Advanced tabular filtering and vectorized operations
- Useful for large datasets or multiple conditions

- Trade-off: Adds external dependency; heavier than a simple list

##### My choice (List)
- Simple, ordered, easy to append filtered names
- Perfect for beginner-level filtering task


#### 4. How do you handle edge/error cases?

- Invalid file path: Catch FileNotFoundError and print a message.
- Missing or malformed columns: Skip rows that do not have required columns.
- Non-numeric salary values: Skip rows where salary cannot be converted to float.
- Empty file: Returns an empty list.
- Very large files: Currently read fully into memory; for very large files, using a generator would be more memory-efficient.
