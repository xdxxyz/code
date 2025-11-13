from openpyxl import Workbook

def export_to_excel(data, file_name):
    """
    Exports the given data to an Excel file.

    Parameters:
    data (list of dict): The data to export, where each dict represents a row.
    file_name (str): The name of the output Excel file.
    """
    workbook = Workbook()
    sheet = workbook.active

    # Write header
    if data:
        headers = data[0].keys()
        sheet.append(headers)

        # Write data rows
        for row in data:
            sheet.append(row.values())

    # Save the workbook
    workbook.save(file_name)