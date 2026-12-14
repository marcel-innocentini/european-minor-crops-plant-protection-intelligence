from pathlib import Path
import unittest
import json
import hashlib
import pandas as pd

ROOT=Path(r"C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence")

class PipelineTests(unittest.TestCase):
    def test_eurostat_normalization_manifest(self):
        p=ROOT/"data/metadata/eurostat_normalization_manifest.json"
        self.assertTrue(p.exists())
        items=json.loads(p.read_text(encoding="utf-8"))
        self.assertEqual(len(items),4)
        counts={x["dataset"]:x["observed_cells"] for x in items}
        self.assertEqual(counts["APRO_CPSH1"],389932)
        self.assertEqual(counts["APRO_CPNH1"],372817)
        self.assertEqual(counts["AEI_FM_SALPEST09"],37696)
        self.assertEqual(counts["AEI_PESTUSE"],123567)

    def test_eumuda_detail_integrity(self):
        d=pd.read_csv(ROOT/"data/interim/eumuda_detailed_public.csv",dtype=str,keep_default_na=False,encoding="utf-8-sig")
        self.assertEqual(len(d),6919)
        self.assertEqual(d["id_use_crop"].nunique(),6919)
        self.assertEqual(d["code_crop"].replace("",pd.NA).nunique(),319)
        self.assertEqual(d["code_pest"].replace("",pd.NA).nunique(),1272)
        self.assertEqual(d["isocountry"].replace("",pd.NA).nunique(),26)

    def test_eumuda_grouped_integrity(self):
        g=pd.read_csv(ROOT/"data/interim/eumuda_grouped_public.csv",dtype=str,keep_default_na=False,encoding="utf-8-sig")
        self.assertEqual(len(g),3873)
        pts=pd.to_numeric(g["prioritytotal"],errors="coerce").sum()
        self.assertAlmostEqual(float(pts),10062.0,places=8)

    def test_minor_major_integrity(self):
        m=pd.read_csv(ROOT/"data/interim/eumuda_minor_major_crops.csv",dtype=str,keep_default_na=False,encoding="utf-8-sig")
        self.assertEqual(len(m),4838)
        self.assertEqual(int((m["is_minor"]=="minor").sum()),4165)
        self.assertEqual(int((m["is_minor"]=="major").sum()),673)

    def test_integrated_join_cardinality(self):
        a=pd.read_csv(ROOT/"data/processed/crop_country_area_2019_2024.csv",dtype=str,keep_default_na=False)
        f=pd.read_csv(ROOT/"data/processed/integrated_crop_country_year_2019_2024.csv",dtype=str,keep_default_na=False)
        self.assertEqual(len(a),len(f))
        self.assertEqual(len(f),10116)

    def test_crosswalk_does_not_force_aggregates(self):
        c=pd.read_csv(ROOT/"data/processed/eurostat_eppo_crosswalk_classified.csv",dtype=str,keep_default_na=False)
        agg=c[c["mapping_tier"]=="AGGREGATE_NO_DIRECT_EPPO"]
        self.assertEqual(len(agg),106)
        self.assertTrue((agg["provisional_analysis_eligible"].str.lower()=="false").all())

    def test_murpi_cross_language_validation(self):
        v=pd.read_csv(ROOT/"data/metadata/murpi_python_r_validation.csv")
        self.assertEqual(len(v),3)
        self.assertTrue(v["pass"].astype(bool).all())
        self.assertTrue((v["max_abs_difference"].abs()<1e-10).all())

    def test_murpi_complete_cases(self):
        m=pd.read_csv(ROOT/"data/processed/murpi_experimental_all_mapped_crops.csv")
        self.assertEqual(len(m),36)
        self.assertEqual(int(m["murpi_complete_case"].astype(bool).sum()),35)

    def test_dashboard_exists_and_contains_panels(self):
        p=ROOT/"dashboard/index.html"
        self.assertTrue(p.exists())
        txt=p.read_text(encoding="utf-8")
        for marker in ['id="priority"','id="murpi"','id="scatter"','id="map"','id="pests"']:
            self.assertIn(marker,txt)
        self.assertIn("MURPI is experimental",txt)

if __name__=="__main__":
    unittest.main(verbosity=2)
