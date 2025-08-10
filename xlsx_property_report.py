from click import option
from odoo import http
from odoo.http import request
import io
import xlsxwriter


class XlsxPropertyReport(http.Controller):

    @http.route(['/property/excel/report/<string: property_ids>'], type="http", auth="user")
    def download_property_excel_report(self):
        output = io.BytesIO()
        workbook = xlsxwriter.Workbook(output, {'in_memory': True})
        worksheet = workbook.add_worksheet('Properties')

        header_format = workbook.add_format({'bold': True, 'bg_color': '#D3D3D3D', 'border': 1, 'align': 'center'})

        headers = ['Name', 'Postcode', 'Garden', 'selling_price']

        for col_num, header in enumerate(headers):
            worksheet.write(0, col_num, header, header_format)
            output.seek(0)

            file_name = 'Property_Report.xlsx'
            return request.make_response(
                output.getvalue(),
                headers=[
                    ('Content-Type', 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'),
                    ('Content-Disposition', 'attachment;filename={file_name}'),
                ]
            )
