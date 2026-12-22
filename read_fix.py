def parse_fix_excerpt(message: str) -> dict[str, str]:
    """Read the tag-value fields in a pipe-separated FIX log excerpt."""
    fields = {}
    for field in message.split("|"):
        tag, value = field.split("=", 1)
        fields[tag] = value
    return fields


if __name__ == "__main__":
    order = "35=D|11=ORD-001|55=AAPL|54=1|38=10|40=2|44=190.00"
    fields = parse_fix_excerpt(order)

    print(f"Order ID: {fields['11']}")
    print(f"Symbol: {fields['55']}")
    print(f"Quantity: {fields['38']}")
