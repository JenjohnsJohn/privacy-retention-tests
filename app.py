def decision(today, expires, held):
    if held is not False:
        return "hold"
    if expires is None:
        return "missing expiry"
    return "review" if today >= expires else "retain"
