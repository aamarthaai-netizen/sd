import pandas as pd
import streamlit as st

# Sheet IDs
MATH_SHEET_ID = "14atHEorCalqbXQAMXYw38r9q2F4dmXg0akZSqD-49K0"
ENGLISH_SHEET_ID = "1fURlvqCRpK_3te9jCzl2Yp31jouuCSioiSsFaCqxdBo"

@st.cache_data(ttl=600)
def load_data(subject, level):
    if subject == "Math":
        sheet_id = MATH_SHEET_ID
    elif subject == "English":
        sheet_id = ENGLISH_SHEET_ID
    else:
        return []

    url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/export?format=csv&sheet={level}"
    
    try:
        df = pd.read_csv(url)
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return []
        
    questions = []
    
    for index, row in df.iterrows():
        # Check if row is somehow completely empty or question is empty
        question_text = ""
        if 'Pertanyaan' in df.columns and pd.notna(row['Pertanyaan']):
            question_text = str(row['Pertanyaan']).strip()
        elif 'soal' in df.columns and pd.notna(row['soal']):
            question_text = str(row['soal']).strip()
            
        if not question_text or question_text.lower() == 'nan':
            continue
            
        options = {}
        # Math format options
        for opt_key in ['A', 'B', 'C', 'D']:
            col_name = f"Pilihan {opt_key}"
            if col_name in df.columns and pd.notna(row[col_name]):
                val = str(row[col_name]).strip()
                if val:
                    options[opt_key] = val
                
        # English format options
        for opt_key in ['A', 'B', 'C', 'D', 'E']:
            if opt_key in df.columns and pd.notna(row[opt_key]):
                val = str(row[opt_key]).strip()
                if val and val.lower() != 'nan':
                    options[opt_key] = val
                
        # Answer
        answer_key = ""
        if 'Kunci Jawaban' in df.columns and pd.notna(row['Kunci Jawaban']):
            answer_key = str(row['Kunci Jawaban']).strip().upper()
        elif 'kunci' in df.columns and pd.notna(row['kunci']):
            answer_key = str(row['kunci']).strip().upper()
            
        # Hint/Explanation
        hint = ""
        if 'show_hint' in df.columns and pd.notna(row['show_hint']):
            hint = str(row['show_hint']).strip()
            if hint.lower() == 'nan': hint = ""
            
        explanation = ""
        if 'desc_kunci' in df.columns and pd.notna(row['desc_kunci']):
            explanation = str(row['desc_kunci']).strip()
            if explanation.lower() == 'nan': explanation = ""
            
        questions.append({
            "question": question_text,
            "options": options,
            "answer": answer_key,
            "hint": hint,
            "explanation": explanation
        })
        
    return questions
