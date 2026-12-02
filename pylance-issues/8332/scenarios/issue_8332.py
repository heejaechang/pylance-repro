def transform(data: bytes, /, count: int = 1, *, suffix: str = "") -> tuple[str, int]:
    return data.decode() * count + suffix, count

chosen = transform
converted = chosen(b"qa", 2, suffix="!")
capital = converted[0].upper()
