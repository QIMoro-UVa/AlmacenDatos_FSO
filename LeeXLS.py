import os
from openpyxl import load_workbook

lstFicheros = [f for f in os.listdir('.')]
for f in lstFicheros:
    if ".xls" in f:
        
        workbook = load_workbook(filename=f, keep_vba=True)  # keep_vba=True to preserve macros
        lstHojas=workbook.sheetnames
        print (lstHojas)

# Access a specific sheet
#sheet = workbook["Listado_FSO_2018-19"]  # Replace "Sheet1" with your sheet name

# Iterate through rows
#for row in sheet.iter_rows(min_row=1, max_row=5, min_col=1, max_col=3, values_only=True):
#    print(row)
