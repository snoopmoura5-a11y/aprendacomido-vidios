import os,importlib.util
def le(k):
    f=os.path.join(os.path.dirname(os.path.abspath(__file__)),'roteiros',k+'.py')
    if not os.path.exists(f): return None
    s=importlib.util.spec_from_file_location('rt',f); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
A=le(os.environ['V']) if 'V' in os.environ else None
if A is not None:
    import passos; passos.S[os.environ['V']]=A.PASSOS
