## Bihar Land Records

We scrape the [Bihar Land Records](http://land.bihar.gov.in/Ror/RoR.aspx). 

### Data and Data Dictionary

The data are hosted on Harvard Dataverse at: https://doi.org/10.7910/DVN/BI4KZS
It is only available to researchers with a valid academic affiliation and with an approved IRB application.

#### Data Dictionary

See the [image](image.png) for what variable was mapped to what data: 

```
v1 name_of_ryot
v2 name_of_father
v3 residence
v4 jati
v5 thana
v6 district
v7 anchal
v8 village
v9 khatadari // account holder number
c1 khata 
c2 name_of_ryot2
c3 khasra // plot number
c4 khet_boundary
c5 land_type
c6 area_acre
c7 area_decimal
c8 area_hectare
c9 dhakal_swaroop
c10 lagaan
c11 terms
c12 gair_dakhildar
c13 orders
c14 jamabandi
```

Some of the accounts have no land record data attached to them. For instance, http://land.bihar.gov.in/Ror/ViewRoRReportNew.aspx?SID=0pk0y0fa3lswwz1nc4zuyl3w&LHID=3101090651000035&KNo=32 

### Restart boundaries in notebook 02

The first chunk starts after the CSV header. To resume after *n* accounts,
skip rows 1 through *n* inclusive, keeping row 0 as the header. The previous
ranges scheduled account position 100,000 twice. The corrected ranges are
for a fresh run with the original row order and one line per account.
Do not mix old and new restart positions or append a completed chunk again.

Saved notebook outputs predate this correction. The last batch shows an
exception, so check account coverage and plot parsing against the source
before using totals. Multiple plots per account are expected. A matching
account ID alone does not establish that every plot was recorded.

Run `python3 -m unittest discover -s tests` with pandas to check the
boundaries on synthetic rows without contacting the portal.

In notebooks 02 and 03 an empty response now stops processing. Check the
failed batch before restarting. A returned account page without a plot
table retains its metadata with empty plot fields so that the CSV columns
stay consistent. A nonempty error page can still require manual inspection.
