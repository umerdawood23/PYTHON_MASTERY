from py_compile import main


def http_status_label(code: int) -> str:
    match code:
        case 200:
            return "OK"
        case 201:
            return "Created"
        case 404:
            return "Not Found"
        case _:
            return "Others" 

if main == "__main__":
    http_status_label()