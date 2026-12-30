# Contract note reconciliation

Python · Decimal arithmetic · Exception reporting

How can a reviewer distinguish a rounding difference from a genuine mismatch or a missing figure?

**[Open interactive demo](https://sumukha355-lab.github.io/contract-note-reconciliation/)** · Fictional data · No installation required

Adjust the gross value reported for TEST-03. The example allows a difference of INR 0.05. Use Reset to restore the starting values.

INR • JavaScript demo using integer paise • Gross values only.

![Screenshot of the interactive example](screenshot.png)

## Sample output

![4 trades checked · 1 variance to review](report.svg)

## Approach

Compare the reported gross trade amount with quantity multiplied by rate. Round to two decimals and classify differences using an illustrative INR 0.05 tolerance.

- Use decimal arithmetic and half-up rounding.
- Show signed variance as reported minus expected gross.
- Separate missing inputs from exact matches and tolerance decisions.

## What a reviewer can do

TEST-02 differs by INR 0.03 and stays within tolerance. TEST-03 is short by INR 2.00. TEST-04 has no reported figure. The last two cases require different follow-up actions.

## Run the demonstration

Download the repository ZIP, extract it and open a terminal in the folder containing [demo.py](demo.py) and [sample.csv](sample.csv). Run with Python 3.11 or later. No package installation or network connection is required.

```sh
python demo.py
```

The script prints a table. The preview is a static rendering of the supplied sample run. Edits to the CSV affect terminal output only. Keep the original headers.

## Try a change

Set TEST-03 reported gross to 1530.00 and rerun. The decision should become Matched. The example covers gross trade values only. Fees, taxes and settlement calculations are outside its scope.

## Scope

This is a focused extract of a larger local application. All examples are fictional. The figures illustrate the logic and do not represent employer results or measured business impact.
