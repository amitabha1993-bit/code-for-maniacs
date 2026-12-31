"""HTTP Status Classifier. Classify status codes, retryability and default reasons using http.HTTPStatus."""
from http import HTTPStatus
RETRYABLE={408,425,429,500,502,503,504}
def classify(code):
    code=int(code)
    if not 100<=code<=599: raise ValueError("status code out of range")
    category={1:"informational",2:"success",3:"redirection",4:"client_error",5:"server_error"}[code//100]
    try: reason=HTTPStatus(code).phrase
    except ValueError: reason="Unknown"
    return {"code":code,"category":category,"reason":reason,"is_success":200<=code<300,
            "is_error":code>=400,"retryable":code in RETRYABLE,"cacheable_by_default":code in (200,203,204,206,300,301,308,404,405,410,414,501)}
def should_retry(code,attempt,max_attempts=3):
    return classify(code)["retryable"] and attempt<max_attempts
