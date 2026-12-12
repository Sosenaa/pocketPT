"""Mask only nonclinical provenance; preserve exact clinical prescription fields."""
from .evidence import OUT,read,save,sha
from copy import deepcopy
from experiments.stage6d.contracts import fingerprint
import shutil
def run():
    records=[]
    for source in sorted((OUT/'review/neutral').iterdir()):
        target=OUT/'review/blind-final'/source.name;shutil.copytree(source,target)
        for label in ('X','Y'):
            p=target/(label+'.json');original=read(p);masked=deepcopy(original)
            # assessment and strategy rationale contain source/experimental origin.
            # Original full artefacts remain elsewhere; working prescription does not change.
            masked['complete_programme']['assessment']='Synthetic programme fixture awaiting independent assessment.'
            masked['complete_programme']['strategy']['rationale']='Complete matched-domain prescription; nonclinical source provenance is withheld for blind assessment.'
            assert original['complete_programme']['weeks']==masked['complete_programme']['weeks']
            p.unlink();save(p,masked)
            records.append({'packet':source.name,'candidate':label,'original_sha256':fingerprint(original),'masked_sha256':fingerprint(masked),
                'clinical_weeks_unchanged':True,'masked_fields':['complete_programme.assessment','complete_programme.strategy.rationale']})
    save(OUT/'review/blinding-audit-SEPARATE.json',records)
if __name__=='__main__':run()
