"""Disposable process queue; no web registration, database or publication seam."""
from collections import deque
from copy import deepcopy
import json
import hashlib
import os
from pathlib import Path
import signal
import subprocess
import sys
import threading
import time
from .contracts import SandboxError,fingerprint

ROOT=Path(__file__).resolve().parents[2]


def memory(pid):
    if sys.platform!='win32':
        try:
            values=dict(line.split(':',1) for line in Path(f'/proc/{pid}/status').read_text().splitlines() if ':' in line)
            return {'rss_bytes':int(values['VmRSS'].split()[0])*1024,'peak_rss_bytes':int(values['VmHWM'].split()[0])*1024}
        except (OSError,KeyError):return None
    import ctypes
    from ctypes import wintypes
    class Counters(ctypes.Structure):
        _fields_=[('cb',wintypes.DWORD),('PageFaultCount',wintypes.DWORD)]+[(n,ctypes.c_size_t) for n in ('PeakWorkingSetSize','WorkingSetSize','QuotaPeakPagedPoolUsage','QuotaPagedPoolUsage','QuotaPeakNonPagedPoolUsage','QuotaNonPagedPoolUsage','PagefileUsage','PeakPagefileUsage')]
    kernel=ctypes.WinDLL('kernel32',use_last_error=True);api=ctypes.WinDLL('psapi',use_last_error=True)
    kernel.OpenProcess.argtypes=[wintypes.DWORD,wintypes.BOOL,wintypes.DWORD];kernel.OpenProcess.restype=wintypes.HANDLE
    kernel.CloseHandle.argtypes=[wintypes.HANDLE];api.GetProcessMemoryInfo.argtypes=[wintypes.HANDLE,ctypes.POINTER(Counters),wintypes.DWORD]
    h=kernel.OpenProcess(0x410,False,pid)
    if not h:return None
    c=Counters();c.cb=ctypes.sizeof(c)
    try:return {'rss_bytes':int(c.WorkingSetSize),'peak_rss_bytes':int(c.PeakWorkingSetSize)} if api.GetProcessMemoryInfo(h,ctypes.byref(c),c.cb) else None
    finally:kernel.CloseHandle(h)


def alive(pid):
    if sys.platform=='win32':
        import ctypes
        from ctypes import wintypes
        k=ctypes.WinDLL('kernel32',use_last_error=True);k.OpenProcess.argtypes=[wintypes.DWORD,wintypes.BOOL,wintypes.DWORD];k.OpenProcess.restype=wintypes.HANDLE;k.GetExitCodeProcess.argtypes=[wintypes.HANDLE,ctypes.POINTER(wintypes.DWORD)];k.CloseHandle.argtypes=[wintypes.HANDLE]
        h=k.OpenProcess(0x1000,False,pid)
        if not h:return False if ctypes.get_last_error()==87 else None
        code=wintypes.DWORD()
        try:return bool(k.GetExitCodeProcess(h,ctypes.byref(code)) and code.value==259)
        finally:k.CloseHandle(h)
    try:os.kill(pid,0);return True
    except ProcessLookupError:return False


def kill_tree(proc):
    if sys.platform=='win32':
        api,handle=proc._stage6d_job
        if not api.TerminateJobObject(handle,1):raise OSError('Cannot terminate owned Windows job object.')
        report={'method':'TerminateJobObject on owned worker/descendant job'}
    else:
        try:os.killpg(proc.pid,signal.SIGKILL)
        except ProcessLookupError:pass
        report={'method':'SIGKILL owned process group'}
    proc.wait(timeout=10);return report


def own_job(proc,affinity):
    """Use owned handles, not a separate taskkill process that may lack rights."""
    if sys.platform!='win32':return
    import ctypes
    from ctypes import wintypes as w
    class Basic(ctypes.Structure):
        _fields_=[('PerProcessUserTimeLimit',ctypes.c_longlong),('PerJobUserTimeLimit',ctypes.c_longlong),('LimitFlags',w.DWORD),('MinimumWorkingSetSize',ctypes.c_size_t),('MaximumWorkingSetSize',ctypes.c_size_t),('ActiveProcessLimit',w.DWORD),('Affinity',ctypes.c_size_t),('PriorityClass',w.DWORD),('SchedulingClass',w.DWORD)]
    class IO(ctypes.Structure):_fields_=[(n,ctypes.c_ulonglong) for n in ('ReadOperationCount','WriteOperationCount','OtherOperationCount','ReadTransferCount','WriteTransferCount','OtherTransferCount')]
    class Extended(ctypes.Structure):_fields_=[('BasicLimitInformation',Basic),('IoInfo',IO)]+[(n,ctypes.c_size_t) for n in ('ProcessMemoryLimit','JobMemoryLimit','PeakProcessMemoryUsed','PeakJobMemoryUsed')]
    k=ctypes.WinDLL('kernel32',use_last_error=True);k.CreateJobObjectW.argtypes=[ctypes.c_void_p,w.LPCWSTR];k.CreateJobObjectW.restype=w.HANDLE;k.SetInformationJobObject.argtypes=[w.HANDLE,ctypes.c_int,ctypes.c_void_p,w.DWORD];k.AssignProcessToJobObject.argtypes=[w.HANDLE,w.HANDLE];k.TerminateJobObject.argtypes=[w.HANDLE,w.UINT];k.CloseHandle.argtypes=[w.HANDLE]
    h=k.CreateJobObjectW(None,None);info=Extended();info.BasicLimitInformation.LimitFlags=0x2000 # KILL_ON_JOB_CLOSE; no memory-guarantee claim.
    if affinity.get('success') and affinity.get('mask'):
        info.BasicLimitInformation.LimitFlags|=0x10;info.BasicLimitInformation.Affinity=affinity['mask']
    if not h:raise OSError(ctypes.get_last_error(),'CreateJobObjectW failed')
    if not k.SetInformationJobObject(h,9,ctypes.byref(info),ctypes.sizeof(info)) or not k.AssignProcessToJobObject(h,int(proc._handle)):
        error=ctypes.get_last_error();k.CloseHandle(h);raise OSError(error,'Owned nested Windows job setup failed')
    proc._stage6d_job=(k,h);proc._stage6d_extended_type=Extended


def release_job(proc):
    if sys.platform=='win32' and getattr(proc,'_stage6d_job',None):
        api,h=proc._stage6d_job;api.CloseHandle(h);proc._stage6d_job=None


def job_memory(proc):
    """Account for venv launchers AND actual Python/native child processes."""
    peak_commit=None
    if sys.platform=='win32':
        import ctypes
        from ctypes import wintypes as w
        class Ids(ctypes.Structure):_fields_=[('assigned',w.DWORD),('listed',w.DWORD),('ids',ctypes.c_size_t*128)]
        api,h=proc._stage6d_job;api.QueryInformationJobObject.argtypes=[w.HANDLE,ctypes.c_int,ctypes.c_void_p,w.DWORD,ctypes.POINTER(w.DWORD)];ids=Ids();used=w.DWORD()
        if not api.QueryInformationJobObject(h,3,ctypes.byref(ids),ctypes.sizeof(ids),ctypes.byref(used)) or ids.assigned!=ids.listed:raise OSError('Cannot obtain complete owned job process list.')
        pids=list(ids.ids[:ids.listed]);extended=proc._stage6d_extended_type()
        if api.QueryInformationJobObject(h,9,ctypes.byref(extended),ctypes.sizeof(extended),ctypes.byref(used)):peak_commit=int(extended.PeakJobMemoryUsed)
    else:
        pids=[];todo=[proc.pid]
        while todo:
            pid=todo.pop()
            if pid in pids:continue
            pids.append(pid)
            try:todo.extend(int(v) for v in Path(f'/proc/{pid}/task/{pid}/children').read_text().split())
            except FileNotFoundError:pass
    processes={pid:m for pid in pids if (m:=memory(pid))}
    return {'rss_bytes':sum(m['rss_bytes'] for m in processes.values()),'processes':processes,'process_count':len(processes),'kernel_peak_job_commit_bytes':peak_commit,'scope':'Simultaneous sampled RSS summed over the complete owned process tree; job commit peak is a separate Windows kernel metric, not RSS.'}


def pin_owned_process(pid,slot):
    if sys.platform!='win32':
        if hasattr(os,'sched_getaffinity'):
            allowed=sorted(os.sched_getaffinity(pid));cpu=allowed[slot%len(allowed)];os.sched_setaffinity(pid,{cpu});return {'method':'sched_setaffinity','cpu':cpu,'success':True}
        return {'method':'unavailable','success':False}
    import ctypes
    from ctypes import wintypes
    k=ctypes.WinDLL('kernel32',use_last_error=True);k.OpenProcess.argtypes=[wintypes.DWORD,wintypes.BOOL,wintypes.DWORD];k.OpenProcess.restype=wintypes.HANDLE;k.GetProcessAffinityMask.argtypes=[wintypes.HANDLE,ctypes.POINTER(ctypes.c_size_t),ctypes.POINTER(ctypes.c_size_t)];k.SetProcessAffinityMask.argtypes=[wintypes.HANDLE,ctypes.c_size_t];k.CloseHandle.argtypes=[wintypes.HANDLE]
    h=k.OpenProcess(0x1200,False,pid)
    if not h:return {'method':'SetProcessAffinityMask','success':False,'error':ctypes.get_last_error()}
    proc_mask=ctypes.c_size_t();system_mask=ctypes.c_size_t()
    try:
        if not k.GetProcessAffinityMask(h,ctypes.byref(proc_mask),ctypes.byref(system_mask)):return {'method':'SetProcessAffinityMask','success':False}
        available=[i for i in range(64) if proc_mask.value&(1<<i)]
        if not available:return {'method':'SetProcessAffinityMask','success':False}
        mask=1<<available[slot%len(available)]
        return {'method':'SetProcessAffinityMask','mask':mask,'success':bool(k.SetProcessAffinityMask(h,mask))}
    finally:k.CloseHandle(h)


class ProcessQueue:
    def __init__(self,root,*,workers=1,capacity=4):
        if type(workers) is not int or not 1<=workers<=2 or type(capacity) is not int or not workers<=capacity<=16:raise ValueError('Small bounded sandbox queue required.')
        self.root=Path(root).resolve();allowed=(ROOT/'.training-evaluation').resolve()
        if not self.root.is_relative_to(allowed) or not self.root.name.startswith('stage6d'):raise ValueError('Only a disposable Stage6D evaluation folder is permitted.')
        self.root.mkdir(parents=True,exist_ok=False);self.workers=workers;self.capacity=capacity;self.jobs={};self.pending=deque();self.active={};self.lock=threading.Lock();self.samples=[]
        self.source_hashes={p.relative_to(ROOT).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in Path(__file__).parent.iterdir() if p.is_file()}
    def submit(self,key,payload,*,deadline=40,memory_bytes=512*1024**2):
        if not isinstance(key,str) or not key or not 0.05<=deadline<=90 or type(memory_bytes) is not int or memory_bytes<=0:raise ValueError('Explicit bounded job limits required.')
        signature=fingerprint(payload)
        with self.lock:
            if key in self.jobs:
                if self.jobs[key]['input_sha256']!=signature:raise SandboxError('duplicate_conflict','Same job key with different input.')
                return key
            if len(self.pending)+len(self.active)>=self.capacity:raise SandboxError('queue_full','Bounded job queue is full.')
            folder=self.root/f'job-{len(self.jobs)+1:03d}';folder.mkdir()
            (folder/'payload.json').write_text(json.dumps(payload,indent=2)+'\n',encoding='utf-8',newline='\n')
            self.jobs[key]={'key':key,'folder':str(folder),'input_sha256':signature,'status':'queued','deadline':deadline,'memory_limit_bytes':memory_bytes,'submitted':time.monotonic()};self.pending.append(key)
            return key
    def _start(self,key):
        j=self.jobs[key];folder=Path(j['folder']);log=open(folder/'console.txt','w',encoding='utf-8')
        env={k:v for k,v in os.environ.items() if k.upper() in {'PATH','SYSTEMROOT','WINDIR','TEMP','TMP','COMSPEC','PATHEXT','LANG','LC_ALL','HOME'}}
        env.update(PYTHONUTF8='1',PYTHONNOUSERSITE='1',OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',NUMEXPR_NUM_THREADS='1')
        p=subprocess.Popen([sys.executable,'-B',str(Path(__file__).with_name('worker.py')),'--payload',str(folder/'payload.json'),'--result',str(folder/'result.json')],cwd=ROOT,env=env,stdout=log,stderr=subprocess.STDOUT,start_new_session=sys.platform!='win32',creationflags=0x08000000 if sys.platform=='win32' else 0)
        affinity=pin_owned_process(p.pid,len(self.active))
        try:own_job(p,affinity)
        except Exception:
            p.kill();p.wait(timeout=10);log.close();raise
        j.update(status='running',pid=p.pid,started=time.monotonic(),affinity={**affinity,'scope':'Windows owned job and descendants' if sys.platform=='win32' else 'Worker CPU affinity; descendants inherit unless explicitly changed'});self.active[key]=(p,log)
    def _stop(self,key,status):
        p,log=self.active[key];j=self.jobs[key]
        try:j['cleanup']=kill_tree(p)
        except Exception as e:
            j.update(status='cleanup_failed',cleanup_failure={'type':type(e).__name__,'message':str(e)});raise
        release_job(p);self.active.pop(key);j.update(status=status,returncode=p.returncode,finished=time.monotonic());log.close()
    def cancel(self,key):
        with self.lock:
            if key in self.pending:self.pending.remove(key);self.jobs[key]['status']='cancelled_before_start'
            elif key in self.active:self._stop(key,'cancelled')
    def poll(self):
        with self.lock:
            for key,(p,log) in list(self.active.items()):
                j=self.jobs[key];sample=job_memory(p)
                if sample:j['last_memory']=sample
                if p.poll() is not None:
                    self.active.pop(key);release_job(p);log.close();j.update(returncode=p.returncode,finished=time.monotonic(),status='outer_deadline' if time.monotonic()-j['started']>j['deadline'] else 'worker_failed' if p.returncode else 'completed')
                    result_path=Path(j['folder'])/'result.json'
                    if j['status']=='completed':
                        try:
                            result=json.loads(result_path.read_text(encoding='utf-8'))
                            if result.get('accepted') is not False or result.get('publication') is not None or result.get('ready_for_acceptance') is not False:raise ValueError('Worker result tried acceptance/publication.')
                            j['result']=result
                        except (OSError,ValueError):j['status']='result_rejected'
                elif sample and sample['rss_bytes']>j['memory_limit_bytes']:self._stop(key,'memory_limit')
                elif time.monotonic()-j['started']>j['deadline']:self._stop(key,'outer_deadline')
            while self.pending and len(self.active)<self.workers:self._start(self.pending.popleft())
            observed={key:job_memory(proc) for key,(proc,log) in self.active.items()}
            self.samples.append({'seconds':time.monotonic(),'active':observed,'aggregate_rss_bytes':sum(v['rss_bytes'] for v in observed.values() if v)})
            return deepcopy(self.jobs)
    def close(self):
        with self.lock:
            errors=[]
            for key in list(self.active):
                try:self._stop(key,'cancelled_on_close')
                except Exception as e:errors.append(str(e))
            for key in self.pending:self.jobs[key]['status']='cancelled_on_close'
            self.pending.clear()
            if errors:raise SandboxError('cleanup_failed','; '.join(errors))
    def snapshot(self):
        with self.lock:return {'platform':sys.platform,'source_byte_sha256':self.source_hashes,'jobs':deepcopy(self.jobs),'memory_samples':deepcopy(self.samples),'memory_limit_scope':'Owned process-tree RSS polled enforcement, not a kernel/cgroup hard guarantee.','production_state_access':False}
