import re

def name_validator(name: str) -> bool:
    return bool(re.fullmatch(r"[a-zA-Zآ-ی ]{3,30}", name))

def family_validator(family: str) -> bool:
    return bool(re.fullmatch(r"[a-zA-Zآ-ی ]{3,40}", family))

def writer_validator(writer: str) -> bool:
    return bool(re.fullmatch(r"[a-zA-Zآ-ی .-]{3,60}", writer))