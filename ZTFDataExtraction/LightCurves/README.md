`ExtractLightCurve.ipynb` -> Provide the ZTF source catalogue file in cell 2, under the variable `SOURCE_LIST`. Note that the catalogue file should be obtained from `Source_Catalogue` folder
  * Light curves are downloaded for each source in the list. Meaning of the columns can be foudn here: https://irsa.ipac.caltech.edu/data/ZTF/docs/ztf_pipelines_deliverables.pdf
  * Note that the LC files are saved only under the condition `catflags==0`. This results in the number of light curve points equivalent to `ngoodobsrel`. These points are not associated with any bad pixels.
  * The notebook creates or updates the a log file (inside `log/`) showing the status of the light curve extraction

`output/` -> Successfully extracted light curve is avaiable here with the source name as its file name.

If there's any https access error, please rerun the full code. The code will extract the light curve starting from the missing sources only. 
