# Branch Code Finder

A simple Streamlit web app that fills **Bank Code** and **Branch Code** in a search file by matching **Bank Branch** names from a main database file.

## How to use (Locally)
1. Install requirements:
```bash
pip install -r requirements.txt
```
2. Run the app:
```bash
streamlit run app.py
```
3. Open the browser at `http://localhost:8501`, upload:
   - `BankBranches.xlsx` (main file with columns: `Bank Branch`, `Bank Code`, `Branch Code`)
   - `search.xlsx` (file with `Bank Branch` column; codes will be filled)

## Deploying online
- Create a GitHub repository and push these files.
- Deploy on Streamlit Cloud (https://share.streamlit.io) and point it to this repository.
- The app will be available online after deployment.

