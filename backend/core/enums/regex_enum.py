from enum import Enum


class RegexEnum(Enum):
    NAME = (
        r'^[A-Z][a-z]{,19}$',
        'Only alphanumeric characters are allowed'
    )
    def __init__(self, patter:str, msg:str):
        self.pattern = patter
        self.msg = msg