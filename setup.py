from setuptools import setup, find_packages

setup(
    name="smart_clock",
    version="1.0.0",
    description="Smart Clock - Tu reloj inteligente personalizable",
    author="Tu Nombre",
    author_email="tu@email.com",
    packages=find_packages(),
    install_requires=[
        "PyQt6>=6.6.0",
        "google-api-python-client>=2.100.0",
        "google-auth-httplib2>=0.1.0",
        "google-auth-oauthlib>=1.1.0"
    ],
    python_requires=">=3.10",
    entry_points={
        'console_scripts': [
            'smart-clock=main:main',
        ],
    },
)