import sys
import csv
import unittest

def filter(file_name, job_type, min_salary):
    filtered_names = []

    try:
        file = open(file_name, 'r')
    except FileNotFoundError:
        print(f"Error: File '{file_name}' not found.")
        return filtered_names

    data = csv.DictReader(file)

    for row in data:
        try:
            salary = float(row['customer_salary'].replace('$', ''))
        except ValueError:
            continue  

        if job_type == "ALL":
            if salary > min_salary:
                filtered_names.append(row['customer_name'])
        else:
            if row['customer_job_category'] == job_type and salary > min_salary:
                filtered_names.append(row['customer_name'])

    file.close()
    return filtered_names

if __name__ == "__main__":

    if len(sys.argv) > 1:
        if len(sys.argv) < 4:
            print("Usage: python filter.py <csv_file> <job_category> <min_salary>")
            sys.exit(1)

        csv_file = sys.argv[1]
        job_category = sys.argv[2]
        try:
            min_salary = float(sys.argv[3])
        except ValueError:
            print("Error: min_salary must be a number.")
            sys.exit(1)

        result = filter(csv_file, job_category, min_salary)
        print("\nFiltered customers:\n")
        for name in result:
            print(name)

    else:
        class TestFilterCustomers(unittest.TestCase):
            
            def test_salary_only(self):
                result = filter("customers_10.csv", "ALL", 10000)
                self.assertIn("Allison Hill", result)

            def test_job_and_salary(self):
                result = filter("customers_10.csv", "IT", 10000)
                self.assertIn("Allison Hill", result)

        unittest.main()
