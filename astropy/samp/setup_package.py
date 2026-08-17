
import os


def get_package_data():
    return {
            'astropy.samp': [os.path.join('data', '*')],
            'astropy.samp.tests': [os.path.join('data', '*')]
           }
