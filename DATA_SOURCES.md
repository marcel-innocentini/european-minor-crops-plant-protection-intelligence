# DATA SOURCES

## Eurostat crop production
Family: apro_cp
Primary tables: apro_cpsh1 (EU standard humidity), apro_cpnh1 (national humidity)
API: https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/
Target period: 2010-latest; country-level first.
Key caution: 2025 onward follows SAIO framework and may affect comparability with earlier years.

## Eurostat pesticides
Sales: aei_fm_salpest09, annual sales of active substances; historical coverage 2011-2024.
Use: aei_pestuse, quantity of active substance used on selected crops; collection is periodic and coverage differs.
Sales must not be allocated directly to crops.

## EUMUDA
Grouped needs: https://www.minoruses.eu/eumuda/table_minor_uses
Individual needs: https://www.minoruses.eu/eumuda/minor_uses_detailled
Public grouped table states last update February 2022 using country data received in 2021.

## EPPO
Global Database: https://gd.eppo.int/
Data Portal: https://data.eppo.int/
EPPO codes and associated names are open data; bulk downloads/API use require free Data Portal registration/token.
