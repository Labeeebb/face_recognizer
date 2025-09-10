import logging
from logging.config import dictConfig

def setup_logging():
    dictConfig({
        'version': 1,
        'disable_existing_loggers': False,
        'formatters': {
            'standard': {
                'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            },
        },
        'handlers': {
            'console': {
                'class': 'logging.StreamHandler',
                'formatter': 'standard',
                'level': logging.INFO,
            },
            'file': {
                'class': 'logging.FileHandler',
                'formatter': 'standard',
                'level': logging.INFO,
                'filename': 'app.log',
            },
        },
        'loggers': {
            'uvicorn.error': {
                'level': logging.INFO,
                'handlers': ['console'],
                'propagate': True,
            },
            'uvicorn.access': {
                'level': logging.INFO,
                'handlers': ['console'],
                'propagate': True,
            },
            'app': {
                'level': logging.INFO,
                'handlers': ['console', 'file'],
                'propagate': True,
            },
        }
    })