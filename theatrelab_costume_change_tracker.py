"""Costume change tracker with feasibility checks."""
class CostumePlot:
    def __init__(self): self.changes=[]  # dicts
    def add(self,actor,from_costume,to_costume,available_sec,needed_sec):
        self.changes.append(dict(actor=actor,frm=from_costume,to=to_costume,
                                 available=available_sec,needed=needed_sec))
    def margin(self,c): return c["available"]-c["needed"]
    def risk(self,c):
        m=self.margin(c)
        return "IMPOSSIBLE" if m<0 else "HIGH" if m<15 else "MEDIUM" if m<45 else "LOW"
    def dressers_needed(self,c):
        return 2 if c["needed"]<60 and self.margin(c)<30 else 1 if c["needed"]<90 else 0
    def report(self):
        rows=[]
        for c in sorted(self.changes,key=lambda x:self.margin(x)):
            rows.append(f"{c['actor']:<10} {c['frm']} -> {c['to']:<14} margin {self.margin(c):>4}s  risk {self.risk(c):<10} dressers {self.dressers_needed(c)}")
        return rows
    def costumes(self):
        s=set()
        for c in self.changes: s.add((c["actor"],c["frm"])); s.add((c["actor"],c["to"]))
        return s
    def laundry_loads(self,per_load=6):
        import math; return math.ceil(len(self.costumes())/per_load)

if __name__=="__main__":
    p=CostumePlot()
    p.add("Juliet","Ball gown","Nightdress",120,75)
    p.add("Romeo","Party mask","Duel outfit",45,50)
    p.add("Nurse","Apron","Street cloak",180,60)
    p.add("Juliet","Nightdress","Wedding dress",90,70)
    print("=== Costume Change Tracker ===")
    for r in p.report(): print(r)
    print(f"Unique costumes: {len(p.costumes())} | laundry loads: {p.laundry_loads()}")
    risky=[c for c in p.changes if p.risk(c) in ("HIGH","IMPOSSIBLE")]
    print(f"Changes needing attention: {len(risky)}")
