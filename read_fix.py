def parse_fix_excerpt(message: str) -> dict[str, str]:
    """Read the tag-value fields in a pipe-separated FIX log excerpt."""
    fields = {}
    for field in message.split("|"):
        tag, value = field.split("=", 1)
        fields[tag] = value
    return fields


def is_execution_report_for_order(
    order_fields: dict[str, str],
    report_fields: dict[str, str],
) -> bool:
    """Check whether an execution report has the order's client order ID."""
    order_id = order_fields.get("11")
    return (
        report_fields.get("35") == "8"
        and bool(order_id)
        and report_fields.get("11") == order_id
    )


if __name__ == "__main__":
    order = "35=D|11=ORD-001|55=AAPL|54=1|38=10|40=2|44=190.00"
    fields = parse_fix_excerpt(order)

    print(f"Order ID: {fields['11']}")
    print(f"Symbol: {fields['55']}")
    print(f"Quantity: {fields['38']}")

    order_type = fields.get("40")
    if order_type == "2":
        print("Order type: Limit")
        print(f"Limit price: {fields.get('44', 'missing')}")
    elif order_type == "1":
        print("Order type: Market")

    report = "35=8|11=ORD-001|150=0|39=0|14=0"
    report_fields = parse_fix_excerpt(report)
    matches_order = is_execution_report_for_order(fields, report_fields)
    print(f"Execution report matches order: {matches_order}")

    partial_fill = "35=8|11=ORD-001|150=F|39=1|14=3|151=7"
    fill_fields = parse_fix_excerpt(partial_fill)
    if is_execution_report_for_order(fields, fill_fields):
        print(f"Shares filled so far: {fill_fields['14']}")
        print(f"Shares still waiting: {fill_fields['151']}")
