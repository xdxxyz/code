from flask import Blueprint, request, jsonify
from services.report_service import ReportService

report_controller = Blueprint('report_controller', __name__)
report_service = ReportService()

@report_controller.route('/reports/daily', methods=['GET'])
def generate_daily_report():
    try:
        report = report_service.generate_daily_report()
        return jsonify(report), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@report_controller.route('/reports/monthly', methods=['GET'])
def generate_monthly_report():
    try:
        report = report_service.generate_monthly_report()
        return jsonify(report), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@report_controller.route('/reports/yearly', methods=['GET'])
def generate_yearly_report():
    try:
        report = report_service.generate_yearly_report()
        return jsonify(report), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@report_controller.route('/reports/export', methods=['GET'])
def export_report_to_excel():
    try:
        report_type = request.args.get('type')
        file_path = report_service.export_report_to_excel(report_type)
        return jsonify({"message": "Report exported successfully", "file_path": file_path}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500