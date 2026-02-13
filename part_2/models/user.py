from dataclasses import dataclass
from typing import Optional
from part_2.models.enums import Gender, Hobby, State


@dataclass
class User:
    first_name: str
    last_name: str
    email: str
    gender: Gender          # будем передавать Gender.MALE и т.д.
    phone: str
    birth_day: str          # '04' (с ведущим нулём)
    birth_month: str        # 'July'
    birth_year: str         # '1944'
    subject: str
    hobby: Hobby            # Hobby.SPORTS и т.д.
    picture: Optional[str] = None
    address: str = ''
    state: Optional[State] = None
    city: str = ''