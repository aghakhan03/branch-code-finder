import streamlit as st
import pandas as pd
from io import BytesIO

st.set_page_config(page_title="Branch Code Finder", page_icon="🏦")
st.title("🏦 Branch Code Finder")
st.write("Upload the main bank database file and the search file. The app will fill Bank Code and Branch Code based on matching 'Bank Branch' names.")

bank_file = st.file_uploader("Upload Main File (BankBranches.xlsx)", type=["xlsx"])
search_file = st.file_uploader("Upload Search File (search.xlsx)", type=["xlsx"])

if bank_file and search_file:
    try:
        bank_data = pd.read_excel(bank_file)
        search_data = pd.read_excel(search_file)
    except Exception as e:
        st.error(f"Error reading files: {e}")
        st.stop()

    # Ensure required columns exist
    required = ['Bank Branch', 'Bank Code', 'Branch Code']
    missing_bank = [c for c in required if c not in bank_data.columns]
    missing_search = ['Bank Branch'] if 'Bank Branch' not in search_data.columns else []

    if missing_bank:
        st.error(f"Main file is missing columns: {missing_bank}")
    elif missing_search:
        st.error("Search file must contain 'Bank Branch' column.")
    else:
        merged = pd.merge(
            search_data,
            bank_data[['Bank Branch', 'Bank Code', 'Branch Code']],
            on='Bank Branch',
            how='left',
            suffixes=('', '_from_main')
        )

        merged['Bank Code'] = merged.get('Bank Code').combine_first(merged.get('Bank Code_from_main'))
        merged['Branch Code'] = merged.get('Branch Code').combine_first(merged.get('Branch Code_from_main'))

        # Keep/return columns in a sensible order
        cols = []
        if 'Bank Code' in merged.columns:
            cols.append('Bank Code')
        if 'Branch Code' in merged.columns:
            cols.append('Branch Code')
        cols.append('Bank Branch')
        result = merged[cols]

        st.success("✅ Bank & Branch Codes Filled Successfully!")

        # Prepare Excel file for download
        towrite = BytesIO()
        result.to_excel(towrite, index=False, engine='openpyxl')
        towrite.seek(0)

        st.download_button(
            label="📥 Download Updated Excel",
            data=towrite,
            file_name="search_filled.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
