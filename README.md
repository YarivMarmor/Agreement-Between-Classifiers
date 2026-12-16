# Agreement Between Classifiers

Software implementation accompanying the paper:

**Agreement Between Classifiers: A Metrological Interpretation**

Authors:  
Yariv N. Marmor  
Emil Bashkansky

Department of Industrial Engineering and Management,  
Braude College of Engineering, Karmiel, Israel

## Overview

This repository contains the software implementation developed for the analysis presented in the paper *Agreement Between Classifiers: A Metrological Interpretation*.

The proposed framework provides a metrological interpretation of agreement in nominal categorical measurements by decomposing disagreement into two main precision components:

- repeatability variation within classifiers;
- inter-classifier variation.

The implementation calculates category-specific agreement measures together with their repeatability and inter-classifier components.

## Main features

The software enables the user to:

- specify the number of categories;
- specify the number of classifiers;
- enter category-dependent conditional classification probabilities;
- calculate repeatability variation;
- calculate inter-classifier variation;
- calculate total variation;
- calculate the corresponding agreement value.

## Software

The software is implemented in Python. Version 1.0.3 adds a graphical desktop application; the original command-line application remains available.

The main Python program is:

`agreement_calculator.py`

## Web edition (preview)

A Streamlit browser interface is available in the `web/` directory, using the same calculation engine as the desktop application. See [web deployment and testing instructions](web/README.md). The Windows release and archived DOI are unchanged.

## Requirements

To run the Python source code:

- Python 3
- NumPy

Install the required package with:

```bash
pip install -r requirements.txt
```

## Running the Python software

Download or clone this repository and run:

```bash
python agreement_calculator.py
```

The program will interactively request:

1. Number of categories (`K`)
2. Number of classifiers (`L`)
3. Conditional classification probabilities for each classifier

Each classifier's probabilities must sum to 1.

## Example

Example with 3 categories and 3 classifiers.

Input:

```text
Number of Categories (K): 3
Number of Classifiers (L): 3

Classifier 1:
0.8
0.1
0.1

Classifier 2:
0.7
0.2
0.1

Classifier 3:
0.9
0.05
0.05
```

Expected output:

```text
Agreement value = 0.4825
Repeatability = 0.4925
Inter-classifier variation = 0.0167
Total variation = 0.5092
```

## Windows executable

A standalone Windows executable is available from the GitHub Releases page.

Current release:

[AgreementCalculator_v1.0.3.exe](https://github.com/YarivMarmor/Agreement-Between-Classifiers/releases/download/v1.0.3/AgreementCalculator_v1.0.3.exe)

The executable does not require Python to be installed.

The Windows executable is built automatically from the source code using GitHub Actions.

### Windows security warning

The executable is currently not digitally signed. Windows Defender SmartScreen may therefore display a warning such as:

**Windows protected your PC**  
or  
**Unknown publisher**

If you downloaded the executable from the official Releases page of this repository and wish to continue:

1. Click **More info**
2. Verify that the displayed file name is `AgreementCalculator_v1.0.2.exe`
3. Click **Run anyway**

The Python source code used to implement the calculations is available in this repository for inspection.

## Privacy

The Windows and command-line versions perform calculations locally. The Streamlit web preview sends entered probabilities to the cloud server for calculation; it does not intentionally persist them to disk or a database. Do not enter confidential or personally identifiable information in the web version.

## Citation

If you use the methodology presented in this repository, please cite the associated paper.

If you use the software implementation in computational work, please also cite the software release.

**Current software version:** v1.0.3

**Archived Zenodo citation version:** v1.0.2  
**DOI:** https://doi.org/10.5281/zenodo.23248937

Suggested software citation:

> Marmor, Y. N., & Bashkansky, E. (2026). *Agreement Between Classifiers* (Version v1.0.2) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.23248937

Citation metadata are also provided in the `CITATION.cff` file.

## License

This project is released under the MIT License.

## Contact

For questions regarding the methodology or implementation, please contact the authors through the corresponding publication.

## Graphical interface (v1.0.3)

Run `python agreement_gui.py` or use the published Windows executable. Enter K and L, then paste a rectangular matrix (one classifier per row, one category per column). Each row must sum to one. Calculate displays the four original measures, and Export CSV saves them. Load example restores the documented reference matrix. Display size and Fit adjust fonts and layout; the editor and viewport have scrollbars. The original command-line program and mathematical formulas remain unchanged. The updated standalone EXE passed automated tests and owner acceptance testing and is publicly available.
