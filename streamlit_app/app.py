from ast import main
import streamlit as st
import pandas as pd
from data_extractor import extract

# Title
st.title("Financial Data Extractor")

# Input box
paragraph = st.text_area("Enter financial paragraph:")


# Button to extract data
if st.button("Extract"):
    if paragraph:
        extracted_data = extract(paragraph) # instead of article text we are here providing the paragraph from the streamlit UI input text.
        data = { # we are creating a dictionary to create a dataframe for the table in streamlit
            # we are creating a table with three columns: Measure, Estimated, and Actual.
            #  The Measure column contains the names of the financial metrics (Revenue and EPS),
            #  while the Estimated and Actual columns contain the corresponding values extracted
            #  from the paragraph.
            'Measure': ['Revenue', 'EPS'],
            'Estimated': [extracted_data['revenue_expected'], extracted_data['eps_expected']],
            'Actual': [extracted_data['revenue_actual'], extracted_data['eps_actual']]
        }
        df = pd.DataFrame(data)
        st.table(df)
    else:
        st.warning("Please enter a paragraph to extract data from.")



