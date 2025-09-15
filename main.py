DCF-Valuation-Tool/
├── data/
│   ├── sample_company1.csv
│   ├── sample_company2.csv
│   └── ... (other sample data files)
├── src/
├── output/
├── README.md
├── requirements.txt
Year,Revenue,EBIT,CapEx,WC_Change,TaxRate,SharesOutstanding
2022,100000,15000,2000,500,0.25,1000
2023,110000,16000,2100,600,0.25,1000
2024,120000,17000,2200,700,0.25,1000
pandas
numpy
matplotlib
plotly
openpyxl
import numpy as np

def calculate_fcf(ebit, capex, wc_change, tax_rate):
    nopat = ebit * (1 - tax_rate)
    fcf = nopat - capex - wc_change
    return fcf

def calculate_wacc(equity, debt, cost_of_equity, cost_of_debt, tax_rate):
    total = equity + debt
    wacc = (equity/total)*cost_of_equity + (debt/total)*cost_of_debt*(1-tax_rate)
    return wacc

def calculate_terminal_value(fcf_last, wacc, growth_rate):
    tv = fcf_last * (1 + growth_rate) / (wacc - growth_rate)
    return tv
