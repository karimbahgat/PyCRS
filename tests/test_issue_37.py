import pycrs
from pycrs.elements import projections


ESRI_102740_OGC_WKT = (
    'PROJCS["NAD_1983_StatePlane_Texas_South_Central_FIPS_4204_Feet",'
    'GEOGCS["GCS_North_American_1983",'
    'DATUM["North_American_Datum_1983",'
    'SPHEROID["GRS_1980",6378137,298.257222101]],'
    'PRIMEM["Greenwich",0],'
    'UNIT["Degree",0.017453292519943295]],'
    'PROJECTION["Lambert_Conformal_Conic_2SP"],'
    'PARAMETER["False_Easting",1968500],'
    'PARAMETER["False_Northing",13123333.33333333],'
    'PARAMETER["Central_Meridian",-99],'
    'PARAMETER["Standard_Parallel_1",28.38333333333333],'
    'PARAMETER["Standard_Parallel_2",30.28333333333334],'
    'PARAMETER["Latitude_Of_Origin",27.83333333333333],'
    'UNIT["Foot_US",0.30480060960121924],'
    'AUTHORITY["EPSG","102740"]]'
)


def test_parse_lambert_conformal_conic_2sp_ogc_wkt():
    crs = pycrs.parse.from_ogc_wkt(ESRI_102740_OGC_WKT)
    assert isinstance(crs.proj, projections.LambertConformalConic2SP)
    proj4_dict = crs.to_proj4(as_dict=True)
    assert proj4_dict["proj"] == "lcc"
    assert proj4_dict["lon_0"] == "-99.0"
    assert proj4_dict["lat_1"] == "28.38333333333333"
    assert proj4_dict["lat_2"] == "30.28333333333334"
    assert proj4_dict["lat_0"] == "27.83333333333333"
    assert proj4_dict["units"] == "us-ft"
    assert 'PROJECTION["Lambert_Conformal_Conic_2SP"]' in crs.to_ogc_wkt()
    assert 'PROJECTION["Lambert_Conformal_Conic"]' in crs.to_esri_wkt()


def test_parse_lambert_conformal_conic_2sp_unknown_wkt():
    crs = pycrs.parse.from_unknown_wkt(ESRI_102740_OGC_WKT)
    assert isinstance(crs.proj, projections.LambertConformalConic2SP)


def test_lambert_conformal_conic_1sp_and_proj4_still_resolve():
    assert (
        projections.find("Lambert_Conformal_Conic", "ogc_wkt")
        is projections.LambertConformalConic
    )
    assert (
        projections.find("Lambert_Conformal_Conic", "esri_wkt")
        is projections.LambertConformalConic
    )
    assert projections.find("lcc", "proj4") is projections.LambertConformalConic
