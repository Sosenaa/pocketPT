# Stage 8.2 — actual request accounting

Usage-derived amounts, not provider invoices. Reasoning is included in output, never charged twice. Conservative accounting retains the frozen 10% regional upper allowance.

| Profile | Phase | Input tokens | Output incl. reasoning | Reasoning subset | Provider wall seconds | Usage-derived USD | Accounted upper USD |
|---|---|---|---|---|---|---|---|
| BALANCED | draft | 10054 | 1612 | 45 | 17.838613 | 0.002059375 | 0.002265313 |
| BALANCED | final | 23641 | 1570 | 41 | 6.357228 | 0.003740050 | 0.004114055 |
| LOWER | draft | 10057 | 1463 | 73 | 7.780866 | 0.001985250 | 0.002183775 |
| LOWER | final | 22310 | 1533 | 57 | 6.077787 | 0.003555175 | 0.003910693 |
| REGIONAL | draft | 10076 | 1557 | 91 | 7.628579 | 0.002034625 | 0.002238088 |
| REGIONAL | final | 22998 | 1499 | 30 | 6.233185 | 0.003624175 | 0.003986593 |
| BEGINNER | draft | 9482 | 1036 | 85 | 4.440490 | 0.001699875 | 0.001869863 |
| BEGINNER | final | 18115 | 1009 | 30 | 4.409951 | 0.002768800 | 0.003045680 |


Total input 126733; output 11279, including 452 reasoning tokens. Usage-derived USD0.021467325; accounted upper USD0.023614060. Approved ceiling USD4.785; consumed scope cannot be reused.
