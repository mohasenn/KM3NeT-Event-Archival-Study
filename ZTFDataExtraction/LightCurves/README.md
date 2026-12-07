`ExtractLightCurve.ipynb` -> Provide the ZTF source list in cell 2, under the variable (`SOURCE_LIST`) 
  * Note that the catalogue file should be obtained from `Source_Catalogue` folder
  * The notebook creates or updates the a log file (inside `log/`) showing the status of the light curve extraction

`output/` -> Successfully extracted light curve is avaiable here with the source name as its file name.

If there's any https access error, please rerun the full code. The code will extract the light curve starting from the missing sources only. 
