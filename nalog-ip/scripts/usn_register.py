"""Сверка подготовленного регистра обычной УСН «Доходы». Только чтение CSV."""
import argparse
import csv
from datetime import date
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path

FIELDS = ["event_id", "tax_date", "kind", "gross", "vat"]
KINDS = {"sale", "refund", "excluded", "review"}


def amount(raw):
    value = Decimal(raw)
    if not value.is_finite() or value < 0 or value != value.quantize(Decimal("0.01")):
        raise ValueError("ожидается неотрицательное число, не более двух знаков после точки")
    return value


def calculate(path, end, rate, complete):
    if (end.month, end.day) not in {(3, 31), (6, 30), (9, 30), (12, 31)}:
        raise ValueError("нужна дата конца отчётного периода")
    if not rate.is_finite() or not 0 <= rate <= 100:
        raise ValueError("ставка должна быть процентом от 0 до 100")

    seen = set()
    totals = {"sale": Decimal(0), "refund": Decimal(0)}
    issues = []
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream)
        if rows.fieldnames != FIELDS:
            raise ValueError("ожидаемый заголовок: " + ",".join(FIELDS))
        for line, row in enumerate(rows, 2):
            try:
                if None in row or None in row.values():
                    raise ValueError("неверное число полей")
                event = row["event_id"].strip()
                if not event or event in seen:
                    raise ValueError("пустой или повторный ID события")
                seen.add(event)
                day = date.fromisoformat(row["tax_date"])
                if day.year != end.year or day > end:
                    raise ValueError("дата вне периода с начала года")
                kind = row["kind"]
                if kind not in KINDS or kind == "review":
                    raise ValueError("не определён налоговый смысл операции")
                gross, vat = amount(row["gross"]), amount(row["vat"])
                if vat > gross or (kind == "excluded" and vat):
                    raise ValueError("НДС не согласуется с суммой или типом строки")
                if kind in totals:
                    totals[kind] += gross - vat
            except (ValueError, InvalidOperation) as error:
                issues.append(f"Строка {line}: {error}")
    if not complete:
        issues.append("Не подтверждена полнота регистра с начала года")
    if issues:
        raise ValueError("\n".join(issues))
    base = totals["sale"] - totals["refund"]
    tax = (max(Decimal(0), base) * rate / 100).quantize(Decimal(1), rounding=ROUND_HALF_UP)
    print(f"Продажи без НДС: {totals['sale']:.2f}; возвраты без НДС: {totals['refund']:.2f}")
    print(f"Доход за вычетом возвратов: {base:.2f}; налог до уменьшений и авансов: {tax}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("register", type=Path)
    parser.add_argument("--end", required=True, type=date.fromisoformat)
    parser.add_argument("--rate", required=True, type=Decimal)
    parser.add_argument("--complete", action="store_true", help="полнота источников подтверждена")
    args = parser.parse_args()
    try:
        calculate(args.register, args.end, args.rate, args.complete)
    except (ValueError, OSError, InvalidOperation, csv.Error) as error:
        parser.exit(2, f"Итог не подтверждён: {error}\n")


if __name__ == "__main__":
    main()
