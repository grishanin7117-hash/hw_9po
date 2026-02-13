from enum import Enum


class Gender(Enum):
    MALE = 'Male'      # gender-radio-1
    FEMALE = 'Female'  # gender-radio-2
    OTHER = 'Other'    # gender-radio-3


class Hobby(Enum):
    SPORTS = 'Sports'   # hobbies-checkbox-1
    READING = 'Reading' # hobbies-checkbox-2
    MUSIC = 'Music'     # hobbies-checkbox-3


class State(Enum):
    NCR = 'NCR'
    UTTAR_PRADESH = 'Uttar Pradesh'
    HARYANA = 'Haryana'
    RAJASTHAN = 'Rajasthan'
 