#!/usr/bin/env python3
import sys
x= float(sys.argv[1])

ahv = 0.087
iv = 0.014
eo = 0.005
alv = 0.011
nbu = 0.0073
pk = 0.0089

AHV = x * ahv
IV = x * iv
EO = x * eo
ALV = x * alv
NBU = x * nbu
PK = x * pk

netto = x - AHV-IV-EO-ALV-NBU-PK

print(f"Bruttolohn	 {x:0.2f}")
print(f"AHV:		-{AHV:0.2f}")
print(f"IV:			-{IV:0.2f}")
print(f"EO:			-{EO:0.2f}")
print(f"ALV:		-{ALV:0.2f}")
print(f"NBU:		-{NBU:0.2f}")
print(f"PK:			-{PK:0.2f}")
print(f"Nettolohn	",netto)

