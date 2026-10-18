"""Generate, not verify, the finite rational inverse witness."""
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import scalar_operator_certificate as cert
import mpmath as mp
mp.mp.dps=150
A,delta,tail=cert.build()
M=mp.matrix([[(mp.mpf(x[0])+x[1])/(2*cert.DEN) for x in row] for row in A])
V=M**-1
v=[[str(int(mp.nint(V[i,j]*cert.DEN))) for j in range(cert.DIM)] for i in range(cert.DIM)]
out={'status':'rational_inverse_witness_not_itself_a_certificate','bits':cert.BITS,'dimension':cert.DIM,'B':'2','scaled_inverse_entries':v}
p=cert.ROOT/'inverse_witness.json';p.write_text(json.dumps(out,indent=2)+'\n');print(p)
