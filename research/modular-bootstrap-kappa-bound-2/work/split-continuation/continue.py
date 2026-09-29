"""Bounded numerical continuation of an actual integer split; not a certificate."""
from argparse import ArgumentParser
from fractions import Fraction
import json
from flint import arb,arb_mat,ctx
from model import OUT,EXTRA,load,q,System,maximum


def fraction_mid(value):
    mantissa,exponent=value.mid().man_exp()
    return Fraction(int(mantissa))*Fraction(2)**int(exponent)


def actual_energy(common,index,alpha,beta,separation):
    energy=common.copy();energy[index]=common[index]+beta*separation
    energy.append(common[index]-alpha*separation)
    return energy


def common_jacobian(jac,index,rows=121):
    return arb_mat([[jac[i,j]+(jac[i,121] if j==index else 0) for j in range(121)] for i in range(rows)])


def norm(system,f,rows=121):
    return maximum(system.relative(f[i,0],i).abs_upper() for i in range(rows))


def solve_common(system,common,index,alpha,beta,separation,max_iteration=16):
    trace=[]
    for iteration in range(max_iteration):
        actual=actual_energy(common,index,alpha,beta,separation)
        f,jac=system.evaluate(actual)
        j=common_jacobian(jac,index)
        rhs=arb_mat([[-f[i,0]] for i in range(121)])
        try:step=j.solve(rhs)
        except ZeroDivisionError:return None,trace,'singular common Jacobian'
        delta=maximum(step[i,0].abs_upper() for i in range(121))
        merit=norm(system,f)
        trace.append(dict(iteration=iteration,step_norm=float(delta),vacuum_relative_residual=float(merit)))
        if delta<arb('1e-60'):
            return common,trace,'converged'
        accepted=False
        for power in range(16):
            damping=q(Fraction(1,2**power))
            trial=[(e+damping*step[i,0]).mid() for i,e in enumerate(common)]
            energies=actual_energy(trial,index,alpha,beta,separation)
            if any(e<=q(max(6,j)) for e,(_,j,n) in zip(energies,system.states[1:])):continue
            tf,_=system.evaluate(energies)
            if norm(system,tf)<merit:
                common=trial;accepted=True;break
        if not accepted:return None,trace,'no pure residual-decreasing step'
    return None,trace,'iteration limit'


def main(args):
    ctx.prec=512
    states,samples=load();index=args.index
    e,j,n=states[index+1];n1=n//2;n2=n-n1
    split_states=states.copy();split_states[index+1]=(e,j,n1);split_states.append((e,j,n2))
    alpha,beta=q(Fraction(n1,n)),q(Fraction(n2,n))
    system=System(split_states,samples+[EXTRA])
    common=[q(e) for e,j,n in states[1:]]
    initial=common.copy();history=[]
    for s in ['0.02','0.05','0.1','0.2','0.3','0.5','0.75','1','1.5','2','3','4']:
        separation=q(s)
        candidate,trace,status=solve_common(system,common,index,alpha,beta,separation)
        record=dict(separation=s,status=status,trace=trace)
        if candidate is not None:
            common=candidate;actual=actual_energy(common,index,alpha,beta,separation)
            f,jac=system.evaluate(actual)
            record.update(extra_relative_interval=system.relative(f[121,0],121).str(30),
                extra_relative=float(system.relative(f[121,0],121)),
                maximum_common_displacement=float(maximum((x-y).abs_upper() for x,y in zip(common,initial))),
                minimum_purity_margin=min(float(x-q(max(6,j))) for x,(_,j,n) in zip(actual,split_states[1:])),
                common_energy_rational=[str(fraction_mid(x)) for x in common],
                actual_energy_rational=[str(fraction_mid(x)) for x in actual])
        history.append(record)
        (OUT/(f'branch-{index}.json')).write_text(json.dumps(dict(bulk_index=index,n1=str(n1),n2=str(n2),extra=EXTRA,history=history),indent=2)+'\n')
        print('atom',index,'s',s,status,{k:record[k] for k in ['extra_relative','maximum_common_displacement','minimum_purity_margin'] if k in record},flush=True)
        if candidate is None or record['extra_relative']<0:break


if __name__=='__main__':
    p=ArgumentParser();p.add_argument('--index',type=int,default=85);main(p.parse_args())
