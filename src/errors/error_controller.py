from .http_bad_request import HttpBadRequestError
from .http_unprocessable_entity import HttpUnprocessableEntityError

def handle_error(error: Exception) -> dict:
    if isinstance(error, (HttpUnprocessableEntityError, HttpBadRequestError)):
        return {
            'status_code': error.status_code,
            'body': {
                "errors": [{
                    'title': error.name,
                    "detail": error.message
                }]
            }
        }

    return {
        'status_code': 500,
        'body': {
            'error': [{
                'title': 'Server Error',
                'detail': str(error)
            }]
        }
    }