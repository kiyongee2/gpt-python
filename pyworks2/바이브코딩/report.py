"""직원명단.xlsx를 읽어 부서별 직원현황 보고서를 만듭니다.

필요한 라이브러리 설치: python -m pip install openpyxl
실행 방법: python report.py
"""

import math
import re
import sys
from pathlib import Path

try:
    from openpyxl import Workbook, load_workbook
    from openpyxl.styles import Font, PatternFill
    from openpyxl.utils import get_column_letter
except ImportError:
    sys.exit("openpyxl이 필요합니다. 먼저 python -m pip install openpyxl 을 실행해 주세요.")


# 실행 위치와 관계없이 이 파일과 같은 폴더의 엑셀 파일을 사용합니다.
FOLDER = Path(__file__).resolve().parent
INPUT_FILE = FOLDER / "직원명단.xlsx"
OUTPUT_FILE = FOLDER / "직원현황_보고서.xlsx"


def read_employees(path):
    """첫 번째 시트의 직원 정보와 열 제목을 읽습니다."""
    workbook = load_workbook(path, read_only=True, data_only=True)
    try:
        sheet = workbook.worksheets[0]
        rows = sheet.iter_rows(values_only=True)
        headers = list(next(rows, ()))
        for required in ("이름", "부서", "월급"):
            if headers.count(required) != 1:
                raise ValueError(f"첫 번째 시트에 '{required}' 열이 정확히 하나 있어야 합니다.")

        department_index = headers.index("부서")
        salary_index = headers.index("월급")
        departments = {}

        for row_number, row in enumerate(rows, start=2):
            if all(value is None for value in row):
                continue
            department = row[department_index]
            salary = row[salary_index]
            if not isinstance(department, str) or not department.strip():
                raise ValueError(f"{row_number}행의 부서를 확인해 주세요.")
            if (
                isinstance(salary, bool)
                or not isinstance(salary, (int, float))
                or not math.isfinite(salary)
            ):
                raise ValueError(
                    f"{row_number}행의 월급이 유효한 숫자가 아닙니다. "
                    "수식이라면 엑셀에서 계산 후 저장해 주세요."
                )
            department = department.strip()
            departments.setdefault(department, []).append(row)

        if not departments:
            raise ValueError("직원 데이터가 없습니다.")
        return headers, salary_index, departments
    finally:
        workbook.close()


def sheet_name(department, used_names):
    """엑셀 시트 이름에 사용할 수 없는 문자를 바꾸고 중복을 피합니다."""
    name = re.sub(r'[\\/*?:\[\]]', "_", department).strip("'") or "부서"
    name = name[:31].strip("'") or "부서"
    candidate = name
    number = 2
    while candidate.casefold() in used_names:
        suffix = f"_{number}"
        candidate = name[: 31 - len(suffix)].rstrip("'") + suffix
        number += 1
    used_names.add(candidate.casefold())
    return candidate


def style_sheet(sheet, widths):
    sheet.freeze_panes = "A2"
    sheet.auto_filter.ref = sheet.dimensions
    for cell in sheet[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="4472C4")
    for column, width in enumerate(widths, start=1):
        sheet.column_dimensions[get_column_letter(column)].width = width


def create_report(headers, salary_index, departments, output_path):
    workbook = Workbook()
    summary = workbook.active
    summary.title = "요약"
    summary.append(["부서", "인원", "월급합계", "평균월급"])
    used_names = {"요약".casefold()}

    for department in sorted(departments):
        employees = departments[department]
        salary_total = sum(row[salary_index] for row in employees)
        summary.append([department, len(employees), salary_total, salary_total / len(employees)])
        if department.startswith("="):
            summary.cell(summary.max_row, 1).data_type = "s"

        sheet = workbook.create_sheet(sheet_name(department, used_names))
        sheet.append(headers)
        for cell, value in zip(sheet[1], headers):
            if isinstance(value, str) and value.startswith("="):
                cell.data_type = "s"
        for employee in employees:
            sheet.append(employee)
            # 원본의 문자열이 수식으로 실행되지 않도록 문자열 형식을 유지합니다.
            for cell, value in zip(sheet[sheet.max_row], employee):
                if isinstance(value, str) and value.startswith("="):
                    cell.data_type = "s"
            sheet.cell(sheet.max_row, salary_index + 1).number_format = '#,##0.##'
        style_sheet(sheet, [20] * len(headers))

    for row in summary.iter_rows(min_row=2, min_col=3, max_col=4):
        for cell in row:
            cell.number_format = '#,##0.##'
    style_sheet(summary, [24, 12, 20, 20])
    workbook.save(output_path)
    workbook.close()


def main():
    try:
        headers, salary_index, departments = read_employees(INPUT_FILE)
        create_report(headers, salary_index, departments, OUTPUT_FILE)
    except (OSError, ValueError) as error:
        print(f"보고서를 만들지 못했습니다: {error}", file=sys.stderr)
        return 1
    print(f"보고서를 저장했습니다: {OUTPUT_FILE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
