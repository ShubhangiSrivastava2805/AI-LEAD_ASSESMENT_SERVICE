import random
import re


def generate_otp():

    otp = ""

    for _ in range(6):
        otp += str(random.randint(0, 9))

    return otp


def validate_email(email):

    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

    return bool(re.match(pattern, email))


def calculate_emi(principal, rate, years):

    monthly_rate = rate / (12 * 100)

    months = years * 12

    emi = (
        principal * monthly_rate *
        ((1 + monthly_rate) ** months)
    ) / (((1 + monthly_rate) ** months) - 1)

    return round(emi, 2)


def mask_pan(pan):

    if len(pan) != 10:
        return "Invalid PAN"

    return pan[:2] + "XXXXX" + pan[-3:]