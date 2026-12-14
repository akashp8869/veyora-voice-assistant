def validate_audio(data: bytes, max_mb: int = 10) -> None:
    if not data:
        raise ValueError("Empty audio")
    if len(data) > max_mb * 1024 * 1024:
        raise ValueError(f"Audio exceeds {max_mb}MB")
