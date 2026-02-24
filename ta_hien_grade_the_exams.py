import pandas as pd
import numpy as np
import re
import os

def main():
    filename = input("Enter a class file to grade (i.e. class1 for class1.txt): ")

    if not filename.lower().endswith('.txt'):
        filename += '.txt'

    try:
        with open(filename, 'r') as file:
            raw_lines = file.readlines()
        print(f"Successfully opened {filename}")
    except FileNotFoundError:
        print("File cannot be found.")
        return

    print("\n**** ANALYZING ****")

    valid_data = []
    invalid_lines_count = 0
    id_pattern = re.compile(r'^N\d{8}$')

    for line in raw_lines:
        line = line.strip()
        if not line: continue

        parts = line.split(',')

        if len(parts) != 26:
            print("Invalid line of data: does not contain exactly 26 values:")
            print(line)
            invalid_lines_count += 1
            continue

        student_id = parts[0]
        if not id_pattern.match(student_id):
            print("Invalid line of data: N# is invalid")
            print(line)
            invalid_lines_count += 1
            continue

        valid_data.append(parts)

    if invalid_lines_count == 0:
        print("No errors found!")

    print("\n**** REPORT ****")
    print(f"Total valid lines of data: {len(valid_data)}")
    print(f"Total invalid lines of data: {invalid_lines_count}")
    print(f"Total lines of data: {len(valid_data) + invalid_lines_count}")

    if not valid_data:
        return

    df = pd.DataFrame(valid_data)
    cols = ['ID'] + [f'Q{i}' for i in range(1, 26)]
    df.columns = cols

    answer_key_str = "B,A,D,D,C,B,D,A,C,C,D,B,A,B,A,C,B,D,A,C,A,A,B,D,D"
    answer_key = np.array(answer_key_str.split(','))

    student_answers = df.iloc[:, 1:].to_numpy()

    score_matrix = np.full(student_answers.shape, -1, dtype=int)
    score_matrix[student_answers == answer_key] = 4
    score_matrix[(student_answers == '') | (pd.isna(student_answers))] = 0

    total_scores = np.sum(score_matrix, axis=1)
    df['Score'] = total_scores

    mean_score = df['Score'].mean()
    max_score = df['Score'].max()
    min_score = df['Score'].min()
    range_score = max_score - min_score
    median_score = df['Score'].median()

    print(f"Mean (average) score: {mean_score:.2f}")
    print(f"Highest score: {int(max_score)}")
    print(f"Lowest score: {int(min_score)}")
    print(f"Range of scores: {int(range_score)}")
    if median_score == int(median_score):
        print(f"Median score: {int(median_score)}")
    else:
        print(f"Median score: {median_score}")

    base_name = os.path.splitext(filename)[0]
    output_filename = f"{base_name}_grades.txt"

    df[['ID', 'Score']].to_csv(output_filename, header=False, index=False)

if __name__ == "__main__":
    main()