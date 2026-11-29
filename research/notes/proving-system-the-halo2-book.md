---
title: Proving system - The halo2 Book
id: proving-system-the-halo2-book
tags:
- plonk
created: '2026-10-24T11:04:32.660792Z'
source: https://zcash.github.io/halo2/design/proving-system.html
source_domain: zcash.github.io
fetched_at: '2026-10-24T11:04:32.659959Z'
fetch_provider: builtin
status: draft
type: note
tier: unknown
content_type: unknown
deprecated: false
---

Proving system - The halo2 Book
Keyboard shortcuts
Press
←
or
→
to navigate between chapters
Press
S
or
/
to search in the book
Press
?
to show this help
Press
Esc
to hide this help
Auto
Light
Rust
Coal
Navy
Ayu
The halo2 Book
Proving system
The Halo 2 proving system can be broken down into five stages:
Commit to polynomials encoding the main components of the circuit:
Cell assignments.
Permuted values and products for each lookup argument.
Equality constraint permutations.
Construct the vanishing argument to constrain all circuit relations to zero:
Standard and custom gates.
Lookup argument rules.
Equality constraint permutation rules.
Evaluate the above polynomials at all necessary points:
All relative rotations used by custom gates across all columns.
Vanishing argument pieces.
Construct the multipoint opening argument to check that all evaluations are consistent
with their respective commitments.
Run the inner product argument to create a polynomial commitment opening proof for the
multipoint opening argument polynomial.
These stages are presented in turn across this section of the book.
Example
To aid our explanations, we will at times refer to the following example constraint
system:
Four advice columns
a
,
b
,
c
,
d
.
One fixed column
f
.
Three custom gates:
a
⋅
b
⋅
c
−
1
​
−
d
=
0
f
−
1
​
⋅
c
=
0
f
⋅
d
⋅
a
=
0
tl;dr
The table below provides a (probably too) succinct description of the Halo 2 protocol.
This description will likely be replaced by the Halo 2 paper and security proof, but for
now serves as a summary of the following sub-sections.
Prover
Verifier
←
t
(
X
)
=
(
X
n
−
1
)
←
F
=
[
F
0
​
,
F
1
​
,
…
,
F
m
−
1
​
]
A
=
[
A
0
​
,
A
1
​
,
…
,
A
m
−
1
​
]
→
←
θ
L
=
[(
A
0
′
​
,
S
0
′
​
)
,
…
,
(
A
m
−
1
′
​
,
S
m
−
1
′
​
)]
→
←
β
,
γ
Z
P
​
=
[
Z
P
,
0
​
,
Z
P
,
1
​
,
…
]
→
Z
L
​
=
[
Z
L
,
0
​
,
Z
L
,
1
​
,
…
]
→
←
y
h
(
X
)
=
t
(
X
)
gate
0
​
(
X
)
+
⋯
+
y
i
⋅
gate
i
​
(
X
)
​
h
(
X
)
=
h
0
​
(
X
)
+
⋯
+
X
n
(
d
−
1
)
h
d
−
1
​
(
X
)
H
=
[
H
0
​
,
H
1
​
,
…
,
H
d
−
1
​
]
→
←
x
e
v
a
l
s
=
[
A
0
​
(
x
)
,
…
,
H
d
−
1
​
(
x
)]
→
Checks
h
(
x
)
←
x
1
​
,
x
2
​
Constructs
h
′
(
X
)
multipoint opening poly
U
=
Commit
(
h
′
(
X
))
→
←
x
3
​
q
evals
​
=
[
Q
0
​
(
x
3
​
)
,
Q
1
​
(
x
3
​
)
,
…
]
→
u
eval
​
=
U
(
x
3
​
)
→
←
x
4
​
Then the prover and verifier:
Construct
finalPoly
(
X
)
as a linear combination of
Q
and
U
using
powers of
x
4
​
;
Construct
finalPolyEval
as the equivalent linear combination of
q
evals
​
and
u
eval
​
; and
Perform
InnerProduct
(
finalPoly
(
X
)
,
x
3
​
,
finalPolyEval
)
.
TODO: Write up protocol components that provide zero-knowledge.