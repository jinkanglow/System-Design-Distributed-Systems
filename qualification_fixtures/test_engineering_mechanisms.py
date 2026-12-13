"""Executable minimal mechanisms; no claim of testing third-party repositories."""
import sqlite3, tempfile, pathlib, unittest, threading, queue, random, statistics

class MechanismTests(unittest.TestCase):
    def test_DDIA_010_optimistic_update_rejects_stale_version(self):
        db=sqlite3.connect(':memory:')
        db.execute('create table account (id integer primary key, balance integer, version integer)')
        db.execute('insert into account values (1,100,0)')
        old=db.execute('select balance,version from account where id=1').fetchone()
        self.assertEqual(db.execute('update account set balance=?,version=version+1 where id=1 and version=?',(old[0]+10,old[1])).rowcount,1)
        self.assertEqual(db.execute('update account set balance=?,version=version+1 where id=1 and version=?',(old[0]+20,old[1])).rowcount,0)
        self.assertEqual(db.execute('select balance from account').fetchone()[0],110)
    def test_DDIA_018_atomic_dedupe(self):
        db=sqlite3.connect(':memory:')
        db.executescript('create table dedupe(id text primary key); create table balance(v integer); insert into balance values(0);')
        def consume(mid):
            with db:
                inserted=db.execute('insert into dedupe(id) values(?) on conflict do nothing',(mid,)).rowcount
                if inserted: db.execute('update balance set v=v+1')
        consume('m1');consume('m1');self.assertEqual(db.execute('select v from balance').fetchone()[0],1)
    def test_OSTEP_005_condition_wait_predicate(self):
        cv=threading.Condition();items=[];out=[]
        def consumer():
            with cv:
                while not items:cv.wait(timeout=1)
                if items:out.append(items.pop())
        t=threading.Thread(target=consumer);t.start()
        with cv: cv.notify_all() # spurious notification before predicate true
        with cv:items.append('work');cv.notify_all()
        t.join(timeout=2);self.assertFalse(t.is_alive());self.assertEqual(out,['work'])
    def test_UDS_008_bounded_queue(self):
        q=queue.Queue(maxsize=2);q.put_nowait(1);q.put_nowait(2)
        with self.assertRaises(queue.Full):q.put_nowait(3)
        self.assertEqual(q.qsize(),2)
    def test_PERF_004_littles_law_consistent_units(self):
        arrival_per_second=20;mean_time_seconds=.15
        self.assertAlmostEqual(arrival_per_second*mean_time_seconds,3)
    def test_PERF_014_paired_benchmark_preserves_raw_samples(self):
        baseline=[12,13,12,14,13];candidate=[10,11,10,12,11]
        self.assertEqual(len(baseline),len(candidate));self.assertLess(statistics.median(candidate),statistics.median(baseline))
        self.assertEqual(sorted(baseline)[-1],14)

if __name__=='__main__':unittest.main()
