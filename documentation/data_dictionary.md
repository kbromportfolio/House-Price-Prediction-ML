# Ames Housing Data Dictionary

## Dataset summary

- **Rows:** 2,930
- **Columns:** 82
- **Target:** `SalePrice`
- **Raw file:** `data/raw/AmesHousing.csv`
- **Duplicate rows:** 0
- **Numerical columns:** 39
- **Categorical columns:** 43

Missing values are reported here for data collection only. Cleaning decisions will be applied and documented in PM03.

| Column | Role | Data Type | Description | Missing | Missing % | Unique | Example Values |
|---|---|---|---|---:|---:|---:|---|
| `Order` | Identifier | int64 | Observation number in the source dataset. | 0 | 0.0 | 2930 | 1; 2; 3 |
| `PID` | Identifier | int64 | Parcel identification number. | 0 | 0.0 | 2930 | 526301100; 526350040; 526351010 |
| `MS SubClass` | Numerical | int64 | Building class identified by the numeric subdivision code. | 0 | 0.0 | 16 | 20; 60; 120 |
| `MS Zoning` | Categorical | object | General zoning classification. | 0 | 0.0 | 7 | RL; RH; FV |
| `Lot Frontage` | Numerical | float64 | Linear feet of street connected to the property. | 490 | 16.72 | 128 | 141.0; 80.0; 81.0 |
| `Lot Area` | Numerical | int64 | Lot size in square feet. | 0 | 0.0 | 1960 | 31770; 11622; 14267 |
| `Street` | Categorical | object | Type of road access. | 0 | 0.0 | 2 | Pave; Grvl |
| `Alley` | Categorical | object | Type of alley access. | 2732 | 93.24 | 2 | Pave; Grvl |
| `Lot Shape` | Categorical | object | General shape of the property. | 0 | 0.0 | 4 | IR1; Reg; IR2 |
| `Land Contour` | Categorical | object | Flatness of the property. | 0 | 0.0 | 4 | Lvl; HLS; Bnk |
| `Utilities` | Categorical | object | Available utility services. | 0 | 0.0 | 3 | AllPub; NoSewr; NoSeWa |
| `Lot Config` | Categorical | object | Lot configuration. | 0 | 0.0 | 5 | Corner; Inside; CulDSac |
| `Land Slope` | Categorical | object | Slope of the property. | 0 | 0.0 | 3 | Gtl; Mod; Sev |
| `Neighborhood` | Categorical | object | Physical location within Ames. | 0 | 0.0 | 28 | NAmes; Gilbert; StoneBr |
| `Condition 1` | Categorical | object | Proximity to a main road or railway. | 0 | 0.0 | 9 | Norm; Feedr; PosN |
| `Condition 2` | Categorical | object | Proximity to a second main road or railway. | 0 | 0.0 | 8 | Norm; Feedr; PosA |
| `Bldg Type` | Categorical | object | Residential building type. | 0 | 0.0 | 5 | 1Fam; TwnhsE; Twnhs |
| `House Style` | Categorical | object | Style of the house. | 0 | 0.0 | 8 | 1Story; 2Story; 1.5Fin |
| `Overall Qual` | Numerical | int64 | Overall material and finish quality rating. | 0 | 0.0 | 10 | 6; 5; 7 |
| `Overall Cond` | Numerical | int64 | Overall condition rating. | 0 | 0.0 | 9 | 5; 6; 7 |
| `Year Built` | Numerical | int64 | Original construction year. | 0 | 0.0 | 118 | 1960; 1961; 1958 |
| `Year Remod/Add` | Numerical | int64 | Remodel or addition year. | 0 | 0.0 | 61 | 1960; 1961; 1958 |
| `Roof Style` | Categorical | object | Roof design. | 0 | 0.0 | 6 | Hip; Gable; Mansard |
| `Roof Matl` | Categorical | object | Roof material. | 0 | 0.0 | 8 | CompShg; WdShake; Tar&Grv |
| `Exterior 1st` | Categorical | object | Primary exterior covering. | 0 | 0.0 | 16 | BrkFace; VinylSd; Wd Sdng |
| `Exterior 2nd` | Categorical | object | Secondary exterior covering. | 0 | 0.0 | 17 | Plywood; VinylSd; Wd Sdng |
| `Mas Vnr Type` | Categorical | object | Masonry veneer type. | 23 | 0.78 | 5 | Stone; None; BrkFace |
| `Mas Vnr Area` | Numerical | float64 | Masonry veneer area in square feet. | 23 | 0.78 | 445 | 112.0; 0.0; 108.0 |
| `Exter Qual` | Categorical | object | Exterior material quality. | 0 | 0.0 | 4 | TA; Gd; Ex |
| `Exter Cond` | Categorical | object | Exterior material condition. | 0 | 0.0 | 5 | TA; Gd; Fa |
| `Foundation` | Categorical | object | Foundation type. | 0 | 0.0 | 6 | CBlock; PConc; Wood |
| `Bsmt Qual` | Categorical | object | Height and quality of the basement. | 80 | 2.73 | 5 | TA; Gd; Ex |
| `Bsmt Cond` | Categorical | object | General basement condition. | 80 | 2.73 | 5 | Gd; TA; Po |
| `Bsmt Exposure` | Categorical | object | Walkout or garden-level basement exposure. | 83 | 2.83 | 4 | Gd; No; Mn |
| `BsmtFin Type 1` | Categorical | object | Rating of the primary finished basement area. | 80 | 2.73 | 6 | BLQ; Rec; ALQ |
| `BsmtFin SF 1` | Numerical | float64 | Type 1 finished basement area in square feet. | 1 | 0.03 | 995 | 639.0; 468.0; 923.0 |
| `BsmtFin Type 2` | Categorical | object | Rating of the secondary finished basement area. | 81 | 2.76 | 6 | Unf; LwQ; BLQ |
| `BsmtFin SF 2` | Numerical | float64 | Type 2 finished basement area in square feet. | 1 | 0.03 | 274 | 0.0; 144.0; 1120.0 |
| `Bsmt Unf SF` | Numerical | float64 | Unfinished basement area in square feet. | 1 | 0.03 | 1137 | 441.0; 270.0; 406.0 |
| `Total Bsmt SF` | Numerical | float64 | Total basement area in square feet. | 1 | 0.03 | 1058 | 1080.0; 882.0; 1329.0 |
| `Heating` | Categorical | object | Heating system type. | 0 | 0.0 | 6 | GasA; GasW; Grav |
| `Heating QC` | Categorical | object | Heating system quality and condition. | 0 | 0.0 | 5 | Fa; TA; Ex |
| `Central Air` | Categorical | object | Whether central air conditioning is present. | 0 | 0.0 | 2 | Y; N |
| `Electrical` | Categorical | object | Electrical system type. | 1 | 0.03 | 5 | SBrkr; FuseA; FuseF |
| `1st Flr SF` | Numerical | int64 | First-floor area in square feet. | 0 | 0.0 | 1083 | 1656; 896; 1329 |
| `2nd Flr SF` | Numerical | int64 | Second-floor area in square feet. | 0 | 0.0 | 635 | 0; 701; 678 |
| `Low Qual Fin SF` | Numerical | int64 | Low-quality finished area in square feet. | 0 | 0.0 | 36 | 0; 390; 362 |
| `Gr Liv Area` | Numerical | int64 | Above-grade living area in square feet. | 0 | 0.0 | 1292 | 1656; 896; 1329 |
| `Bsmt Full Bath` | Numerical | float64 | Number of full basement bathrooms. | 2 | 0.07 | 4 | 1.0; 0.0; 2.0 |
| `Bsmt Half Bath` | Numerical | float64 | Number of half basement bathrooms. | 2 | 0.07 | 3 | 0.0; 1.0; 2.0 |
| `Full Bath` | Numerical | int64 | Number of full above-grade bathrooms. | 0 | 0.0 | 5 | 1; 2; 3 |
| `Half Bath` | Numerical | int64 | Number of half above-grade bathrooms. | 0 | 0.0 | 3 | 0; 1; 2 |
| `Bedroom AbvGr` | Numerical | int64 | Number of bedrooms above grade. | 0 | 0.0 | 8 | 3; 2; 1 |
| `Kitchen AbvGr` | Numerical | int64 | Number of kitchens. | 0 | 0.0 | 4 | 1; 2; 3 |
| `Kitchen Qual` | Categorical | object | Kitchen quality. | 0 | 0.0 | 5 | TA; Gd; Ex |
| `TotRms AbvGrd` | Numerical | int64 | Total rooms above grade. | 0 | 0.0 | 14 | 7; 5; 6 |
| `Functional` | Categorical | object | Home functionality rating. | 0 | 0.0 | 8 | Typ; Mod; Min1 |
| `Fireplaces` | Numerical | int64 | Number of fireplaces. | 0 | 0.0 | 5 | 2; 0; 1 |
| `Fireplace Qu` | Categorical | object | Fireplace quality. | 1422 | 48.53 | 5 | Gd; TA; Po |
| `Garage Type` | Categorical | object | Garage location. | 157 | 5.36 | 6 | Attchd; BuiltIn; Basment |
| `Garage Yr Blt` | Numerical | float64 | Year the garage was built. | 159 | 5.43 | 103 | 1960.0; 1961.0; 1958.0 |
| `Garage Finish` | Categorical | object | Interior garage finish. | 159 | 5.43 | 3 | Fin; Unf; RFn |
| `Garage Cars` | Numerical | float64 | Garage capacity in cars. | 1 | 0.03 | 6 | 2.0; 1.0; 3.0 |
| `Garage Area` | Numerical | float64 | Garage area in square feet. | 1 | 0.03 | 603 | 528.0; 730.0; 312.0 |
| `Garage Qual` | Categorical | object | Garage quality. | 159 | 5.43 | 5 | TA; Fa; Gd |
| `Garage Cond` | Categorical | object | Garage condition. | 159 | 5.43 | 5 | TA; Fa; Gd |
| `Paved Drive` | Categorical | object | Paved driveway indicator. | 0 | 0.0 | 3 | P; Y; N |
| `Wood Deck SF` | Numerical | int64 | Wood deck area in square feet. | 0 | 0.0 | 380 | 210; 140; 393 |
| `Open Porch SF` | Numerical | int64 | Open porch area in square feet. | 0 | 0.0 | 252 | 62; 0; 36 |
| `Enclosed Porch` | Numerical | int64 | Enclosed porch area in square feet. | 0 | 0.0 | 183 | 0; 170; 184 |
| `3Ssn Porch` | Numerical | int64 | Three-season porch area in square feet. | 0 | 0.0 | 31 | 0; 238; 224 |
| `Screen Porch` | Numerical | int64 | Screen porch area in square feet. | 0 | 0.0 | 121 | 0; 120; 144 |
| `Pool Area` | Numerical | int64 | Pool area in square feet. | 0 | 0.0 | 14 | 0; 144; 480 |
| `Pool QC` | Categorical | object | Pool quality. | 2917 | 99.56 | 4 | Ex; Gd; TA |
| `Fence` | Categorical | object | Fence quality. | 2358 | 80.48 | 4 | MnPrv; GdPrv; GdWo |
| `Misc Feature` | Categorical | object | Additional miscellaneous feature. | 2824 | 96.38 | 5 | Gar2; Shed; Othr |
| `Misc Val` | Numerical | int64 | Value of miscellaneous features. | 0 | 0.0 | 38 | 0; 12500; 500 |
| `Mo Sold` | Numerical | int64 | Month of sale. | 0 | 0.0 | 12 | 5; 6; 4 |
| `Yr Sold` | Numerical | int64 | Year of sale. | 0 | 0.0 | 5 | 2010; 2009; 2008 |
| `Sale Type` | Categorical | object | Type of sale. | 0 | 0.0 | 10 | WD ; New; COD |
| `Sale Condition` | Categorical | object | Condition of sale. | 0 | 0.0 | 6 | Normal; Partial; Family |
| `SalePrice` | Target | int64 | Sale price in dollars; target variable. | 0 | 0.0 | 1032 | 215000; 105000; 172000 |
