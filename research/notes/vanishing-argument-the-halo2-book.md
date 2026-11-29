---
title: Vanishing argument - The halo2 Book
id: vanishing-argument-the-halo2-book
tags:
- plonk
created: '2026-10-24T11:04:33.659820Z'
source: https://zcash.github.io/halo2/design/proving-system/vanishing.html
source_domain: zcash.github.io
fetched_at: '2026-10-24T11:04:33.659038Z'
fetch_provider: builtin
status: draft
type: note
tier: unknown
content_type: unknown
deprecated: false
---

Vanishing argument - The halo2 Book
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
Vanishing argument
Having committed to the circuit assignments, the prover now needs to demonstrate that the
various circuit relations are satisfied:
The custom gates, represented by polynomials
gate
i
​
(
X
)
.
The rules of the lookup arguments.
The rules of the equality constraint permutations.
Each of these relations is represented as a polynomial of degree
d
(the maximum degree
of any of the relations) with respect to the circuit columns. Given that the degree of the
assignment polynomials for each column is
n
−
1
, the relation polynomials have degree
d
(
n
−
1
)
with respect to
X
.
In our
example
, these would be the gate polynomials, of
degree
3
n
−
3
:
gate
0
​
(
X
)
=
a
0
​
(
X
)
⋅
a
1
​
(
X
)
⋅
a
2
​
(
X
ω
−
1
)
−
a
3
​
(
X
)
gate
1
​
(
X
)
=
f
0
​
(
X
ω
−
1
)
⋅
a
2
​
(
X
)
gate
2
​
(
X
)
=
f
0
​
(
X
)
⋅
a
3
​
(
X
)
⋅
a
0
​
(
X
)
A relation is satisfied if its polynomial is equal to zero. One way to demonstrate this is
to divide each polynomial relation by the vanishing polynomial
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
, which
is the lowest-degree polynomial that has roots at every
ω
i
. If relation’s polynomial
is perfectly divisible by
t
(
X
)
, it is equal to zero over the domain (as desired).
This simple construction would require a polynomial commitment per relation. Instead, we
commit to all of the circuit relations simultaneously: the verifier samples
y
, and then
the prover constructs the quotient polynomial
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
y
⋅
gate
1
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
+
…
​
,
where the numerator is a random (the prover commits to the cell assignments before the
verifier samples
y
) linear combination of the circuit relations.
If the numerator polynomial (in formal indeterminate
X
) is perfectly divisible by
t
(
X
)
, then with high probability all relations are satisfied.
Conversely, if at least one relation is not satisfied, then with high probability
h
(
x
)
⋅
t
(
x
)
will not equal the evaluation of the numerator at
x
. In this case,
the numerator polynomial would not be perfectly divisible by
t
(
X
)
.
Committing to
h
(
X
)
h
(
X
)
has degree
d
(
n
−
1
)
−
n
(because the divisor
t
(
X
)
has degree
n
). However, the
polynomial commitment scheme we use for Halo 2 only supports committing to polynomials of
degree
n
−
1
(which is the maximum degree that the rest of the protocol needs to commit
to). Instead of increasing the cost of the polynomial commitment scheme, the prover split
h
(
X
)
into pieces of degree
n
−
1
h
0
​
(
X
)
+
X
n
h
1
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
,
and produces blinding commitments to each piece
H
=
[
Commit
(
h
0
​
(
X
))
,
Commit
(
h
1
​
(
X
))
,
…
,
Commit
(
h
d
−
1
​
(
X
))]
.
Evaluating the polynomials
At this point, we have committed to all properties of the circuit. The verifier now
wants to see if the prover committed to the correct
h
(
X
)
polynomial. The verifier
samples
x
, and the prover produces the purported evaluations of the various polynomials
at
x
, for all the relative offsets used in the circuit, as well as
h
(
X
)
.
In our
example
, this would be:
a
0
​
(
x
)
a
1
​
(
x
)
a
2
​
(
x
)
,
a
2
​
(
x
ω
−
1
)
a
3
​
(
x
)
f
0
​
(
x
)
,
f
0
​
(
x
ω
−
1
)
h
0
​
(
x
)
, …,
h
d
−
1
​
(
x
)
The verifier checks that these evaluations satisfy the form of
h
(
X
)
:
t
(
x
)
gate
0
​
(
x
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
x
)
+
…
​
=
h
0
​
(
x
)
+
⋯
+
x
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
x
)
Now content that the evaluations collectively satisfy the gate constraints, the verifier
needs to check that the evaluations themselves are consistent with the original
circuit commitments
, as well as
H
. To implement this
efficiently, we use a
multipoint opening argument
.