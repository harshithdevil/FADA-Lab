FADA LAB - EXPERIMENT 2
Data Cleaning & Manipulation with NumPy and Pandas

Student: SYED ADIL
Roll No: 25MVICBR0052
Section: CSEICB
Year & Semester: II-II
GitHub: https://github.com/Syedadilbasha/FADA-Lab.git

FILES
- experiment2_data_cleaning.py : Main Python program
- sales.csv                    : Sample sales dataset
- requirements.txt             : Required Python libraries
- cleaned_sales.csv            : Created automatically after running

RUN IN VISUAL STUDIO CODE
1. Extract this ZIP file.
2. Open the extracted FADA_Experiment_2_VS_Code folder in VS Code.
3. Open Terminal > New Terminal.
4. (Optional) Create a virtual environment:
      python -m venv .venv
5. Install required libraries:
      python -m pip install -r requirements.txt
6. Run the program:
      python experiment2_data_cleaning.py

The dataset intentionally includes a missing quantity, a duplicate row,
and an invalid quantity value so the cleaning steps can be demonstrated.
The program replaces invalid/missing numeric values with the column mean,
removes duplicate rows, calculates sales, filters, sorts, groups and
compares NumPy vectorized multiplication with a Python loop.
