"""Browser interface for the unchanged Agreement Between Classifiers engine."""
from pathlib import Path
import sys

# Community Cloud runs this entrypoint from the repository root.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import streamlit as st
from web.web_model import EXAMPLE, METRICS, evaluate, results_csv

st.set_page_config(page_title="Agreement Between Classifiers", page_icon="📊", layout="wide")

def load_example():
    st.session_state.update(k=3, l=3, matrix=EXAMPLE, result=None)

def clear_matrix():
    st.session_state.update(matrix="", result=None)

if "matrix" not in st.session_state:
    load_example()

st.title("Agreement Between Classifiers")
st.markdown("**A Metrological Interpretation** · Web preview")
st.caption("Yariv N. Marmor and Emil Bashkansky · Braude College of Engineering, Karmiel, Israel")

with st.container(border=True):
    st.subheader("Probability matrix")
    st.caption("Paste a matrix from Excel or enter numbers separated by tabs, spaces, commas or semicolons. One classifier per row; one category per column. Each row must sum to 1.")
    st.info("Cloud processing: entered probabilities are sent to the Streamlit server for calculation. Do not enter confidential or identifiable data. The app does not intentionally save your inputs to a database or disk.")
    a, b = st.columns(2)
    k = a.number_input("Categories (K)", min_value=2, max_value=100, step=1, key="k")
    l = b.number_input("Classifiers (L)", min_value=2, max_value=100, step=1, key="l")
    matrix = st.text_area("Conditional classification probabilities", key="matrix", height=220, max_chars=300_000)
    calc_col, example_col, clear_col = st.columns(3)
    calculate = calc_col.button("Calculate", type="primary", use_container_width=True)
    example_col.button("Load example", on_click=load_example, use_container_width=True)
    clear_col.button("Clear matrix", on_click=clear_matrix, use_container_width=True)

signature = (k, l, matrix)
if st.session_state.result is not None and st.session_state.result[0] != signature:
    st.session_state.result = None
if calculate:
    try:
        result = evaluate(matrix, k, l)
        st.session_state.result = (signature, result)
    except ValueError as error:
        st.session_state.result = None
        st.error(str(error))

st.subheader("Results")
if st.session_state.result is None:
    st.caption("Select Calculate to evaluate the current matrix.")
else:
    result = st.session_state.result[1]
    left, right = st.columns(2)
    for i, (key, label) in enumerate(METRICS.items()):
        (left if i % 2 == 0 else right).metric(label, f"{result[key]:.6f}")
    st.caption(f"Calculated for {l} classifiers and {k} categories.")
    st.download_button("Export results (CSV)", results_csv(result),
                       file_name="agreement_results.csv", mime="text/csv")

with st.expander("About the method and citation"):
    st.markdown("The method decomposes disagreement into repeatability variation within classifiers and inter-classifier variation. This web interface calls the same numerical function as the Windows v1.0.3 application.")
    st.markdown("**Software citation:** Marmor, Y. N., & Bashkansky, E. (2026). *Agreement Between Classifiers* (v1.0.2, archived software). Zenodo. [DOI](https://doi.org/10.5281/zenodo.23248937). The web preview is not a separate archived release.")
    st.markdown("[Source code, documentation and Windows download](https://github.com/YarivMarmor/Agreement-Between-Classifiers) · MIT License")
