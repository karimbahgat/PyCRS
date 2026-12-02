import pycrs
from pycrs.elements import cs, datums, parameters, projections, units


ALBERS_OGC_WKT = (
    'PROJCS["NAD_1983_Albers",'
    'GEOGCS["NAD83",'
    'DATUM["North_American_Datum_1983",'
    'SPHEROID["GRS 1980",6378137,298.2572221010042,AUTHORITY["EPSG","7019"]],'
    'AUTHORITY["EPSG","6269"]],'
    'PRIMEM["Greenwich",0],'
    'UNIT["degree",0.0174532925199433],'
    'AUTHORITY["EPSG","4269"]],'
    'PROJECTION["Albers_Conic_Equal_Area"],'
    'PARAMETER["standard_parallel_1",29.5],'
    'PARAMETER["standard_parallel_2",45.5],'
    'PARAMETER["latitude_of_center",23],'
    'PARAMETER["longitude_of_center",-96],'
    'PARAMETER["false_easting",0],'
    'PARAMETER["false_northing",0],'
    'UNIT["metre",1,AUTHORITY["EPSG","9001"]]]'
)


def test_albers_ogc_wkt_to_proj4_uses_lon_0_and_lat_0():
    crs = pycrs.parse.from_ogc_wkt(ALBERS_OGC_WKT)
    proj4 = crs.to_proj4()
    assert "+lonc=" not in proj4
    assert "+lon_0=-96.0" in proj4
    assert "+lat_0=23.0" in proj4
    proj4_dict = crs.to_proj4(as_dict=True)
    assert proj4_dict["proj"] == "aea"
    assert proj4_dict["lon_0"] == "-96.0"
    assert proj4_dict["lat_0"] == "23.0"
    assert proj4_dict["lat_1"] == "29.5"
    assert proj4_dict["lat_2"] == "45.5"


def test_oblique_mercator_preserves_lonc():
    geogcs = cs.GeogCS(
        "WGS 84", datums.WGS84(), parameters.PrimeMeridian(0), units.Degree()
    )
    omerc_crs = cs.ProjCS(
        "Hotine_Oblique_Mercator",
        geogcs,
        projections.ObliqueMercator(),
        [
            parameters.LatitudeCenter(4.0),
            parameters.LongitudeCenter(102.25),
            parameters.Azimuth(323.0257905),
            parameters.ScalingFactor(0.99984),
        ],
        units.Meter(),
    )
    proj4 = omerc_crs.to_proj4()
    assert "+lonc=102.25" in proj4
    assert "+lat_0=4.0" in proj4
    assert "+lon_0=" not in proj4
