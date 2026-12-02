import os
import subprocess
import sys

import pycrs
from pycrs.elements import projections


WKT_EPSG_2000 = '''PROJCS["Anguilla 1957 / British West Indies Grid",
    GEOGCS["Anguilla 1957",
        DATUM["Anguilla_1957",
            SPHEROID["Clarke 1880 (RGS)",6378249.145,293.465,
                AUTHORITY["EPSG","7012"]],
            AUTHORITY["EPSG","6600"]],
        PRIMEM["Greenwich",0,
            AUTHORITY["EPSG","8901"]],
        UNIT["degree",0.0174532925199433,
            AUTHORITY["EPSG","9122"]],
        AUTHORITY["EPSG","4600"]],
    PROJECTION["Transverse_Mercator"],
    PARAMETER["latitude_of_origin",0],
    PARAMETER["central_meridian",-62],
    PARAMETER["scale_factor",0.9995],
    PARAMETER["false_easting",400000],
    PARAMETER["false_northing",0],
    UNIT["metre",1,
        AUTHORITY["EPSG","9001"]],
    AXIS["Easting",EAST],
    AXIS["Northing",NORTH],
    AUTHORITY["EPSG","2000"]]'''


def test_transverse_mercator_wkt_resolves_to_tmerc():
    for parser in (
        pycrs.parse.from_ogc_wkt,
        pycrs.parse.from_esri_wkt,
        pycrs.parse.from_unknown_wkt,
    ):
        crs = parser(WKT_EPSG_2000)
        assert isinstance(crs.proj, projections.TransverseMercator)
        assert crs.to_proj4().startswith("+proj=tmerc ")


def test_projection_find_deterministic_and_preserves_utm_proj4():
    assert (
        projections.find("Transverse_Mercator", "ogc_wkt")
        is projections.TransverseMercator
    )
    assert (
        projections.find("Transverse_Mercator", "esri_wkt")
        is projections.TransverseMercator
    )
    assert projections.find("tmerc", "proj4") is projections.TransverseMercator
    assert projections.find("utm", "proj4") is projections.UTM
    assert projections.UTM().to_ogc_wkt() == 'PROJECTION["Transverse_Mercator"]'
    assert projections.find("Stereographic", "esri_wkt") is projections.Stereographic
    assert (
        projections.find("Polar_Stereographic", "ogc_wkt")
        is projections.PolarStereographic
    )


def test_transverse_mercator_deterministic_across_hash_seeds():
    outputs = set()
    code = (
        "import pycrs; "
        f"wkt = {WKT_EPSG_2000!r}; "
        "print(pycrs.parse.from_ogc_wkt(wkt).to_proj4())"
    )
    for seed in ("1", "42", "999", "12345"):
        env = os.environ.copy()
        env["PYTHONHASHSEED"] = seed
        res = subprocess.run(
            [sys.executable, "-c", code],
            env=env,
            capture_output=True,
            text=True,
            check=True,
        )
        outputs.add(res.stdout.strip())
    assert len(outputs) == 1
    assert next(iter(outputs)).startswith("+proj=tmerc ")
