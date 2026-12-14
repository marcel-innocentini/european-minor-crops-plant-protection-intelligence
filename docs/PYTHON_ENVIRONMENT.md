# Verified Python environment

Verified on 2026-12-14.

- Python 3.9.5 (QGIS 3.28.6 embedded Python)
- pandas 1.1.3
- numpy 1.24.1
- geopandas available
- shapely available
- requests available

HTTP acquisition is performed by PowerShell scripts because the embedded QGIS Python SSL runtime is not portable into the project virtual environment on the verified Windows machine.

The core analysis intentionally avoids pyarrow, duckdb and pytest dependencies. Automated tests use Python's standard-library unittest.
