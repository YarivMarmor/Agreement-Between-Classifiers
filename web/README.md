# Agreement Between Classifiers — Web preview

The web interface reuses the unchanged `agreement_calculator.calculate_metrics`
function from Windows v1.0.3. This is a preview of the interface, not a new
validated scientific release or new DOI.

## Deploy to Streamlit Community Cloud

1. Sign in at https://share.streamlit.io/ and connect GitHub.
2. Create an app from an existing repository.
3. Repository: `YarivMarmor/Agreement-Between-Classifiers`.
4. Branch: `streamlit-web-preview` for testing (use `main` once merged).
5. Main file path: `web/streamlit_app.py`.
6. In Advanced settings choose Python 3.12. The dependencies are in
   `web/requirements.txt`. The root desktop dependencies stay unchanged.
7. Choose an available app URL and deploy. Open the app, click Calculate on
   the prefilled example, and compare the four results below. Verify the CSV.

## Run locally and test

From the repository root with Python 3.12:

```bash
python -m pip install -r web/requirements.txt
python -m unittest web.test_web_model web.test_streamlit_app -v
python -m streamlit run web/streamlit_app.py
```

Reference result (3 categories, 3 classifiers):

| Metric | Value |
|---|---:|
| Agreement value | 0.482500 |
| Repeatability | 0.492500 |
| Inter-classifier variation | 0.016667 |
| Total variation | 0.509167 |

The UI supports 2–100 categories and classifiers to bound cloud resource
use. Use browser zoom (Ctrl +/- or Cmd +/-) if needed. Inputs are sent to
the cloud server and kept in the user's Streamlit session; the app does not
intentionally persist them or use a database. Do not submit sensitive data.
The desktop version continues to run locally. See the repository root for
citation and licensing information.
