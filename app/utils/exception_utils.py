def safe_division(a, b):

    try:
        return a / b

    except ZeroDivisionError:
        return "Cannot divide by zero"

    except Exception as e:
        return str(e)