"""Summarize measured trials only; empty logs cannot pass."""
import argparse,csv,json,math,statistics
p=argparse.ArgumentParser();p.add_argument('log',nargs='?');a=p.parse_args()
gaps=(2.5,3.5,4.5)
def check(rows):
    groups={}
    for r in rows:
        k=float(r['gap_mm'])
        mode=r['test_mode'].strip().lower()
        if mode not in ('suction_on','suction_off'): raise ValueError('invalid test_mode')
        if k not in gaps: raise ValueError('unexpected nominal gap')
        measured,speed,seed,bin_,left,residue,t,w=(float(r[x]) for x in
        ('measured_gap_mm','pass_speed_mps','seeded_mass_g','bin_gain_g','floor_left_g','shoe_residue_g','elapsed_s','mean_input_w'))
        v=(measured,speed,seed,bin_,left,residue,t,w)
        if not all(map(math.isfinite,v)) or min(v)<0 or min(measured,speed,seed,t)<=0 or (mode=='suction_on' and w<=0):
            raise ValueError('missing, nonphysical, or invalid measurement')
        closure=abs(seed-bin_-left-residue)/seed
        valid=abs(measured-k)<=0.25 and abs(speed-0.15)<=0.015 and closure<=0.10
        state=groups.setdefault((k,mode),{'valid':[],'excluded':[]})
        if not valid:
            state['excluded'].append({'id':r['trial_id'],'gap_error_mm':round(measured-k,4),'speed_error_mps':round(speed-.15,4),'mass_balance_error_pct':round(100*closure,2)})
        else:
            state['valid'].append((100*bin_/seed, w*t/3600))
    report={}
    for k,mode in ((gap,mode) for gap in gaps for mode in ('suction_on','suction_off')):
        group=groups.get((k,mode),{'valid':[],'excluded':[]})
        good=group['valid']
        report[f'{k:.1f}_{mode}']={'valid_n':len(good),'median_pickup_pct':round(statistics.median(x[0] for x in good),2) if good else None,
        'median_input_Wh':round(statistics.median(x[1] for x in good),4) if good else None,
        'excluded':group['excluded']}
    return report
if __name__=='__main__':
    if a.log:
        with open(a.log,newline='') as f: print(json.dumps(check(csv.DictReader(f)),indent=2))
    else:
        d=.065;v=.26;rpm=v*60/(math.pi*d)
        print(json.dumps({'wheel_rpm_for_modeled_0p26_mps':round(rpm,2),'wheel_no_load_mps_at_100rpm':round(math.pi*d*100/60,4),
             'new_candidate_stall_extrapolation_two_drives_A_at_12V':3.6,'not_continuous_current_or_system_power_rating':True},indent=2))
