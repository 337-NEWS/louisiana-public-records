# Pecan Island orphan-well GIS screening

**Dataset license:** 337.NEWS's original contributions to the identified datasets are licensed under [CC BY 4.0](../../LICENSE.md); see the scope, exclusions, and attribution guidance. Underlying public records and third-party materials are not relicensed.
Retrieved January 1, 2027. Source: Louisiana DCE SONRIS public ArcGIS Oil/Gas Wells layer: https://sonris-gis.dnr.la.gov/arcgis/rest/services/DNRSvc/OC/MapServer/0

Public query endpoint: https://sonris-gis.dnr.la.gov/arcgis/rest/services/DNRSvc/OC/MapServer/0/query
- Named fields query: FIELD_NAME LIKE '%PECAN ISLAND%'. 168 distinct well serials (150 Pecan Island, 18 Pecan Island North). No current status 23 or 26 and no orphan flags in either named field.
- Spatial query (bounding box): SURFACE_LAT_DEC_DEG BETWEEN 29.35 AND 29.94 AND SURFACE_LONG_DEC_DEG BETWEEN -92.80 AND -92.10. 3,119 unique serials, retrieved in four pages via orderByFields WELL_SERIAL_NUM ASC. Filtered to <=20 great-circle miles from 29.646610, -92.453190 (University of North Texas Digital Library: https://digital.library.unt.edu/explore/locations/p10580/). Earth radius 3958.76 miles. Distances are straight-line and do not imply parcel inclusion.
- Current orphan records: WELL_STATUS_CODE 23 (Act 404 orphan well, engineering) or 26 (Act 404 orphan well, injection/mining). 25 records, 22 in Vermilion and 3 in Cameron; all also have ORPHANED_FLAG Y. An orphan flag alone is not current orphan status: 100 flagged within 20 miles, of which 25 are status 23/26, 63 status 30, 9 status 29, 1 status 28 and 2 status 33. The latter two need clarification from DCE. Status 28 is not treated as confirmed plugged; the GIS label describes an inability to locate the well.
- All 2,252 well records within 20 miles; 29/30 = 1,736; 03 = 237; 23/26 = 25; remaining 254 are other codes. Counts are of distinct well serials, not distinct surface sites; directional/alternate well records may share coordinates. Expired permits do not establish physical wells were drilled. No individual well inspections, remediation, or liability have been verified. Sonris Data Portal profile/list cross-check unavailable because automated access is restricted.
- Map data use as-reported surface coordinates; date fields converted from Unix milliseconds to ISO date (UTC). GeoJSON contains 100 orphan-flagged records, classified using present well status. The CSV current orphan inventory contains 25.
- SpaceX coastal-use permit P20260831 reference point: 29°32′43.84″N, 92°18′37.57″W = 29.5455111111, -92.3104361111 (source: https://louisianaaihub.com/sources/2026-11-23-evidence/DCE_P20260831_RequestForInformation_20261123.pdf). 157 well records within 5 miles, no status 23/26, five orphan-history flags. This is not a parcel or construction corridor overlay. Nearest currently orphan-classified record to that point: 163553, 9.91 mi.

## Files
- [Original complete ZIP](pecan-island-well-research-2027-01-01.zip) (includes the original README; files also available individually below).
- [All well records within 20 miles](all-well-records-20mi.csv)
- [Orphan-flagged records](all-orphan-flagged-20mi.csv)
- [Current orphan well records](pecan-island-current-orphan-wells-20mi.csv) (byte-identical to current-orphan-wells-20mi.csv inside ZIP)
- [Named Pecan Island fields](named-pecan-island-fields.csv)
- [Orphan-flagged wells GeoJSON](orphan-flagged-wells-20mi.geojson)

This is original research; it is not an official determination about any specific project parcel or a finding of contamination.
