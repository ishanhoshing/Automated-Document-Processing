def normalize_fields(fields):
    if fields.get("dealer_name"):
        fields["dealer_name"] = fields["dealer_name"].strip()
    return fields
