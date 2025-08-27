
import time
class FreezeTime:
    def __init__(self, target_epoch): self.target=target_epoch
    def __enter__(self):
        self._orig_time=time.time; self._orig_gmtime=time.gmtime; self._orig_local=time.localtime
        epoch=self.target
        time.time=lambda: epoch
        time.gmtime=lambda *a,**k: self._orig_gmtime(epoch)
        time.localtime=lambda *a,**k: self._orig_local(epoch)
        return self
    def __exit__(self,*exc):
        time.time=self._orig_time; time.gmtime=self._orig_gmtime; time.localtime=self._orig_local
if __name__=='__main__':
    FUTURE=2_200_000_000
    print('real:', time.time())
    with FreezeTime(FUTURE): print('frozen:', time.time())
