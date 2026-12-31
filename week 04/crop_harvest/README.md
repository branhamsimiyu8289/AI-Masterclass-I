# Crop Harvest Report

File: `crop_harvest.py`

Parses an inline CSV of field harvests using `csv.DictReader` and prints target status and percentage achieved for each crop.

## Sample Output
```text
Field            Crop         Bags Harvested  Target Bags       Status      % of Target
------------------------------------------------------------------------------------------
Field A          Maize        150                  200          Short by 50 bags  (75.00%)
Field B          Wheat        80                   100          Short by 20 bags  (80.00%)
Field C          Rice         120                  150          Short by 30 bags  (80.00%)
Field D          Soybeans     90                   100          Short by 10 bags  (90.00%)
Field E          Sorghum      60                    80          Short by 20 bags  (75.00%)
```
