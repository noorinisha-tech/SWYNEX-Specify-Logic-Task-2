# Verilog Digital Controller — Internship Task 02

## Project summary
This repository contains a small synthesizable combinational Verilog module and validation materials.

**Logic inferred from the supplied screenshots:** `output_y = (~reset) & enable & input_a & input_b`.

The visible 16-row table shows output `1` only for `reset=0, enable=1, input_a=1, input_b=1`; all other rows show `0`. The screenshots do not include the original CSV files, so the included CSVs are explicitly marked **reconstructed** from the visible table and field dictionary. Replace them with the official files if your internship portal provides them.

## Files
- `rtl/digital_controller.v` — synthesizable Verilog module.
- `tb/tb_digital_controller.v` — self-checking testbench for all 16 input combinations.
- `data/practice-data-reconstructed.csv` — 16 visible truth-table combinations.
- `data/data-dictionary-reconstructed.csv` — fields and meanings visible in the screenshot.
- `validation/validation-template-completed.csv` — three task-specific validation cases.
- `scripts/validate_data.py` — checks CSV schema, missing values, binary constraints, and output values.
- `validation/python-reference-check.log` — actual result of running the Python validator; it is not an HDL simulation log.
- `docs/submission-report.pdf` — report for review/submission.

## Design assumptions
1. `reset` is active-high and forces the output low.
2. The module is combinational because the supplied fields contain no clock and the truth table describes direct input/output behavior.
3. `enable` gates the output.
4. The output is the AND of `enable`, `input_a`, `input_b`, and inverted `reset`.
5. All hardware inputs are one-bit binary signals. Missing/empty values and values other than `0` or `1` are rejected by the CSV validation script before simulation.

These are interpretations of the screenshots, not additional requirements stated in the brief. Confirm reset polarity and intended function with your internship mentor if a fuller specification exists.

## Run the data validation
From the repository root:
```bash
python scripts/validate_data.py data/practice-data-reconstructed.csv
```

## Run the Verilog testbench
Install Icarus Verilog, then from the repository root:
```bash
iverilog -g2012 -o controller_sim rtl/digital_controller.v tb/tb_digital_controller.v
vvp controller_sim
```
Expected final line: `SUMMARY tests=16 errors=0`.

The current prepared evidence includes a Python reference/data validation run. The Verilog testbench is supplied, but an HDL simulator was not available in the preparation environment; run the commands above and save the terminal output as additional HDL simulation evidence before final submission.

## GitHub upload
1. Sign in to https://github.com and select **New repository**.
2. Name it `verilog-digital-controller` (or a name your internship requires).
3. Choose Public only if your internship permits public sharing; otherwise choose Private.
4. Create the repository. Do not initialize it with a README because this folder already has one.
5. In the repository page choose **Add file → Upload files**.
6. Upload the contents of this folder, preserving the folder structure (`rtl`, `tb`, `data`, `validation`, `scripts`, `docs`).
7. Enter commit message `Add Verilog digital controller internship submission` and click **Commit changes**.
8. Open the repository and confirm all files are present. Copy the repository URL for your internship submission form.

Never upload passwords, API keys, personal/student records, or confidential files. Do not publish the repository if your internship rules require private work.
