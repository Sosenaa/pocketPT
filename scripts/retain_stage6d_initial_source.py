"""Recover the exact pre-repair sandbox source against recorded matrix hashes."""
import hashlib
import io
import json
from pathlib import Path
import tarfile
ROOT=Path(__file__).resolve().parents[1]


def main():
    proof=json.loads((ROOT/'.training-evaluation/stage6d-final-matrix/summary.json').read_text())['source_byte_sha256'];saved={}
    for name,h in proof.items():
        p=ROOT/name;raw=p.read_bytes();s=raw.decode()
        if hashlib.sha256(raw).hexdigest()==h:saved[name]=raw;continue
        if p.name=='provider.py':
            s=s.replace("            if type(identity) is not int or not 1<=identity<=len(self.rows):\n                self.stopped=True;raise SandboxError('budget_stop','Unknown reservation identity.')\n",'')
            s=s.replace("        with self.lock:\n            self.stopped=True\n            if type(identity) is not int or not 1<=identity<=len(self.rows):raise SandboxError('budget_stop','Unknown reservation identity.')\n            self.rows[identity-1]['status']='failed_reservation_retained'", "        with self.lock:self.rows[identity-1]['status']='failed_reservation_retained';self.stopped=True")
            s=s.replace("            try:raw=self.provider.complete(deepcopy(task))\n            except Exception as e:raise SandboxError('strategy_provider_failure',str(e)) from e\n            record['raw_response']=deepcopy(raw)","            raw=self.provider.complete(deepcopy(task));record['raw_response']=deepcopy(raw)")
        elif p.name=='critique.py':s=s.replace("            try:raw=self.provider.complete(deepcopy(task))\n            except Exception as e:raise SandboxError('critique_provider_failure',str(e)) from e\n            record['raw_response']=deepcopy(raw);value=parse(raw,task.schema)","            raw=self.provider.complete(deepcopy(task));record['raw_response']=deepcopy(raw);value=parse(raw,task.schema)")
        elif p.name=='pipeline.py':s=s.replace("            if code in ('strategy_provider_failure','critique_provider_failure'):status=code\n",'')
        elif p.name=='test_sandbox.py':
            a=s.index('    def test_invalid_reservation_identity_cannot_settle_another_request');b=s.index('    def test_mock_favourable_never_accepts_or_publishes',a);s=s[:a]+s[b:]
        elif p.name=='runtime.py':
            a=s.index('def kill_tree(');b=s.index('def pin_owned_process(',a)
            old="""def kill_tree(proc):
    if proc.poll() is not None:return {'already_exited':True}
    if sys.platform=='win32':
        r=subprocess.run(['taskkill','/PID',str(proc.pid),'/T','/F'],capture_output=True,text=True,timeout=10)
        report={'method':'taskkill /T /F on owned job PID','returncode':r.returncode}
    else:os.killpg(os.getpgid(proc.pid),signal.SIGKILL);report={'method':'SIGKILL owned process group'}
    proc.wait(timeout=10);return report


"""
            s=s[:a]+old+s[b:]
            s=s.replace("        try:own_job(p)\n        except Exception:\n            p.kill();p.wait(timeout=10);log.close();raise\n",'')
            a=s.index('        p,log=self.active[key];j=self.jobs[key]');b=s.index('    def cancel(',a)
            s=s[:a]+"        p,log=self.active.pop(key);j=self.jobs[key];j['cleanup']=kill_tree(p);j.update(status=status,returncode=p.returncode,finished=time.monotonic());log.close()\n"+s[b:]
            s=s.replace("self.active.pop(key);release_job(p);log.close();j.update", "self.active.pop(key);log.close();j.update")
            s=s.replace("            errors=[]\n            for key in list(self.active):\n                try:self._stop(key,'cancelled_on_close')\n                except Exception as e:errors.append(str(e))", "            for key in list(self.active):self._stop(key,'cancelled_on_close')")
            s=s.replace("            if errors:raise SandboxError('cleanup_failed','; '.join(errors))\n",'')
        else:raise RuntimeError('Unexpected source change: '+name)
        data=s.encode();assert hashlib.sha256(data).hexdigest()==h,name;saved[name]=data
    p=ROOT/'.training-evaluation/stage6d-initial-matrix-source.tar.gz'
    with tarfile.open(p,'w:gz') as t:
        for name,data in saved.items():
            info=tarfile.TarInfo(name);info.size=len(data);t.addfile(info,io.BytesIO(data))
    print(len(saved),'exact original source byte hashes recovered; current source untouched.')


if __name__=='__main__':main()
