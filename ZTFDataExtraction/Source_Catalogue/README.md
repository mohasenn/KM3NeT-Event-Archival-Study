`ExtractCatalogue.ipynb` ->  provide the co-ordinates in cell 2, RA and DEC.

 * The code outputs a CSV file with list of ZTF sources found within the co-ordinates above and within 1200 arcsec [box search region](https://irsa.ipac.caltech.edu/onlinehelp/catalogs/#searching.box).

 * Note that the sources are selected from the catalogue where there are atleast 3 points in the light curve (selected based on the variable `ngoodobsrel`). 

The meaning of the column names of the output source list file can be found here: https://irsa.ipac.caltech.edu/workspace/TMP_cbvLz7_3513586/Gator/irsa/2770177/dd_2770177.html 

`irsa_ztf_catalog_search_results_ra_94.3_dec_minus_7.8_box_1200_arcsec_9403.csv` -> An example source list with the co-ordinates centered at 94.3 and -7.8 .
