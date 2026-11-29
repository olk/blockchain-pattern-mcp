---
title: solady/src/utils/LibTransient.sol at main · Vectorized/solady · GitHub
id: soladysrcutilslibtransientsol-at-main-vectorizedsolady-github
tags:
- storage-packing
created: '2026-10-24T11:29:01.204813Z'
source: https://github.com/Vectorized/solady/blob/main/src/utils/LibTransient.sol
source_domain: github.com
fetched_at: '2026-10-24T11:29:01.202166Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
---

solady/src/utils/LibTransient.sol at main · Vectorized/solady · GitHub
Skip to content
You signed in with another tab or window.
Reload
to refresh your session.
You signed out in another tab or window.
Reload
to refresh your session.
You switched accounts on another tab or window.
Reload
to refresh your session.
Dismiss alert
Files
Expand file tree
main
/
LibTransient.sol
Copy path
Blame
More file actions
Blame
More file actions
Latest commit
History
History
History
963 lines (849 loc) · 36.9 KB
main
/
LibTransient.sol
Copy path
Top
File metadata and controls
Code
Blame
963 lines (849 loc) · 36.9 KB
Raw
Copy raw file
Download raw file
Open symbols panel
Edit and raw actions
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
54
55
56
57
58
59
60
61
62
63
64
65
66
67
68
69
70
71
72
73
74
75
76
77
78
79
80
81
82
83
84
85
86
87
88
89
90
91
92
93
94
95
96
97
98
99
100
101
102
103
104
105
106
107
108
109
110
111
112
113
114
115
116
117
118
119
120
121
122
123
124
125
126
127
128
129
130
131
132
133
134
135
136
137
138
139
140
141
142
143
144
145
146
147
148
149
150
151
152
153
154
155
156
157
158
159
160
161
162
163
164
165
166
167
168
169
170
171
172
173
174
175
176
177
178
179
180
181
182
183
184
185
186
187
188
189
190
191
192
193
194
195
196
197
198
199
200
201
202
203
204
205
206
207
208
209
210
211
212
213
214
215
216
217
218
219
220
221
222
223
224
225
226
227
228
229
230
231
232
233
234
235
236
237
238
239
240
241
242
243
244
245
246
247
248
249
250
251
252
253
254
255
256
257
258
259
260
261
262
263
264
265
266
267
268
269
270
271
272
273
274
275
276
277
278
279
280
281
282
283
284
285
286
287
288
289
290
291
292
293
294
295
296
297
298
299
300
301
302
303
304
305
306
307
308
309
310
311
312
313
314
315
316
317
318
319
320
321
322
323
324
325
326
327
328
329
330
331
332
333
334
335
336
337
338
339
340
341
342
343
344
345
346
347
348
349
350
351
352
353
354
355
356
357
358
359
360
361
362
363
364
365
366
367
368
369
370
371
372
373
374
375
376
377
378
379
380
381
382
383
384
385
386
387
388
389
390
391
392
393
394
395
396
397
398
399
400
401
402
403
404
405
406
407
408
409
410
411
412
413
414
415
416
417
418
419
420
421
422
423
424
425
426
427
428
429
430
431
432
433
434
435
436
437
438
439
440
441
442
443
444
445
446
447
448
449
450
451
452
453
454
455
456
457
458
459
460
461
462
463
464
465
466
467
468
469
470
471
472
473
474
475
476
477
478
479
480
481
482
483
484
485
486
487
488
489
490
491
492
493
494
495
496
497
498
499
500
501
502
503
504
505
506
507
508
509
510
511
512
513
514
515
516
517
518
519
520
521
522
523
524
525
526
527
528
529
530
531
532
533
534
535
536
537
538
539
540
541
542
543
544
545
546
547
548
549
550
551
552
553
554
555
556
557
558
559
560
561
562
563
564
565
566
567
568
569
570
571
572
573
574
575
576
577
578
579
580
581
582
583
584
585
586
587
588
589
590
591
592
593
594
595
596
597
598
599
600
601
602
603
604
605
606
607
608
609
610
611
612
613
614
615
616
617
618
619
620
621
622
623
624
625
626
627
628
629
630
631
632
633
634
635
636
637
638
639
640
641
642
643
644
645
646
647
648
649
650
651
652
653
654
655
656
657
658
659
660
661
662
663
664
665
666
667
668
669
670
671
672
673
674
675
676
677
678
679
680
681
682
683
684
685
686
687
688
689
690
691
692
693
694
695
696
697
698
699
700
701
702
703
704
705
706
707
708
709
710
711
712
713
714
715
716
717
718
719
720
721
722
723
724
725
726
727
728
729
730
731
732
733
734
735
736
737
738
739
740
741
742
743
744
745
746
747
748
749
750
751
752
753
754
755
756
757
758
759
760
761
762
763
764
765
766
767
768
769
770
771
772
773
774
775
776
777
778
779
780
781
782
783
784
785
786
787
788
789
790
791
792
793
794
795
796
797
798
799
800
801
802
803
804
805
806
807
808
809
810
811
812
813
814
815
816
817
818
819
820
821
822
823
824
825
826
827
828
829
830
831
832
833
834
835
836
837
838
839
840
841
842
843
844
845
846
847
848
849
850
851
852
853
854
855
856
857
858
859
860
861
862
863
864
865
866
867
868
869
870
871
872
873
874
875
876
877
878
879
880
881
882
883
884
885
886
887
888
889
890
891
892
893
894
895
896
897
898
899
900
901
902
903
904
905
906
907
908
909
910
911
912
913
914
915
916
917
918
919
920
921
922
923
924
925
926
927
928
929
930
931
932
933
934
935
936
937
938
939
940
941
942
943
944
945
946
947
948
949
950
951
952
953
954
955
956
957
958
959
960
961
962
963
// SPDX-License-Identifier: MIT
pragma solidity
^
0.8.4
;
/// @notice Library for transient storage operations.
/// @author Solady (https://github.com/vectorized/solady/blob/main/src/utils/LibTransient.sol)
/// @author Modified from Transient Goodies by Philogy (https://github.com/Philogy/transient-goodies/blob/main/src/TransientBytesLib.sol)
///
/// @dev Note: The functions postfixed with `Compat` will only use transient storage on L1.
/// L2s are super cheap anyway.
/// For best safety, always clear the storage after use.
library
LibTransient
{
/*´:°•.°+.*•´.*:˚.°*.˚•´.°:°•.°•.*•´.*:˚.°*.˚•´.°:°•.°+.*•´.*:*/
/*                          STRUCTS                           */
/*.•°:°.´+˚.*°.˚:*.´•*.+°.•°:´*.´•*.•°.•°:°.´:•˚°.*°.˚:*.´+°.•*/
/// @dev Pointer struct to a `uint256` in transient storage.
struct
TUint256
{
uint256
_spacer;
}
/// @dev Pointer struct to a `int256` in transient storage.
struct
TInt256
{
uint256
_spacer;
}
/// @dev Pointer struct to a `bytes32` in transient storage.
struct
TBytes32
{
uint256
_spacer;
}
/// @dev Pointer struct to a `address` in transient storage.
struct
TAddress
{
uint256
_spacer;
}
/// @dev Pointer struct to a `bool` in transient storage.
struct
TBool
{
uint256
_spacer;
}
/// @dev Pointer struct to a `bytes` in transient storage.
struct
TBytes
{
uint256
_spacer;
}
/// @dev Pointer struct to a stack pointer generator in transient storage.
/// This stack does not directly take in values. Instead, it generates pointers
/// that can be casted to any of the other transient storage pointer struct.
struct
TStack
{
uint256
_spacer;
}
/*´:°•.°+.*•´.*:˚.°*.˚•´.°:°•.°•.*•´.*:˚.°*.˚•´.°:°•.°+.*•´.*:*/
/*                       CUSTOM ERRORS                        */
/*.•°:°.´+˚.*°.˚:*.´•*.+°.•°:´*.´•*.•°.•°:°.´:•˚°.*°.˚:*.´+°.•*/
/// @dev The transient stack is empty.
error
StackIsEmpty
();
/*´:°•.°+.*•´.*:˚.°*.˚•´.°:°•.°•.*•´.*:˚.°*.˚•´.°:°•.°+.*•´.*:*/
/*                         CONSTANTS                          */
/*.•°:°.´+˚.*°.˚:*.´•*.+°.•°:´*.´•*.•°.•°:°.´:•˚°.*°.˚:*.´+°.•*/
/// @dev The storage slot seed for converting a transient slot to a storage slot.
/// `bytes4(keccak256("_LIB_TRANSIENT_COMPAT_SLOT_SEED"))`.
uint256
private constant
_LIB_TRANSIENT_COMPAT_SLOT_SEED
=
0x5a0b45f2
;
/// @dev Multiplier to stack base slot, so that in the case where two stacks
/// share consecutive base slots, their pointers will likely not overlap. A prime.
uint256
private constant
_STACK_BASE_SALT
=
0x9e076501211e1371b
;
/// @dev The canonical address of the transient registry.
/// See: https://gist.github.com/Vectorized/4ab665d7a234ef5aaaff2e5091ec261f
address
internal constant
REGISTRY
=
0x000000000000297f64C7F8d9595e43257908F170
;
/*´:°•.°+.*•´.*:˚.°*.˚•´.°:°•.°•.*•´.*:˚.°*.˚•´.°:°•.°+.*•´.*:*/
/*                     UINT256 OPERATIONS                     */
/*.•°:°.´+˚.*°.˚:*.´•*.+°.•°:´*.´•*.•°.•°:°.´:•˚°.*°.˚:*.´+°.•*/
/// @dev Returns a pointer to a `uint256` in transient storage.
function
tUint256
(
bytes32
tSlot
)
internal
pure
returns
(TUint256
storage
ptr
) {
/// @solidity memory-safe-assembly
assembly
{
ptr.slot
:=
tSlot
}
}
/// @dev Returns a pointer to a `uint256` in transient storage.
function
tUint256
(
uint256
tSlot
)
internal
pure
returns
(TUint256
storage
ptr
) {
/// @solidity memory-safe-assembly
assembly
{
ptr.slot
:=
tSlot
}
}
/// @dev Returns the value at transient `ptr`.
function
get
(TUint256
storage
ptr
)
internal
view
returns
(
uint256
result
) {
/// @solidity memory-safe-assembly
assembly
{
result
:=
tload
(ptr.slot)
}
}
/// @dev Returns the value at transient `ptr`.
function
getCompat
(TUint256
storage
ptr
)
internal
view
returns
(
uint256
result
) {
result
=
block
.
chainid
==
1
?
get
(ptr)
:
_compat
(ptr)._spacer;
}
/// @dev Sets the value at transient `ptr`.
function
set
(TUint256
storage
ptr
,
uint256
value
)
internal
{
/// @solidity memory-safe-assembly
assembly
{
tstore
(ptr.slot, value)
}
}
/// @dev Sets the value at transient `ptr`.
function
setCompat
(TUint256
storage
ptr
,
uint256
value
)
internal
{
if
(
block
.
chainid
==
1
)
return
set
(ptr, value);
_compat
(ptr)._spacer
=
value;
}
/// @dev Clears the value at transient `ptr`.
function
clear
(TUint256
storage
ptr
)
internal
{
/// @solidity memory-safe-assembly
assembly
{
tstore
(ptr.slot,
0
)
}
}
/// @dev Clears the value at transient `ptr`.
function
clearCompat
(TUint256
storage
ptr
)
internal
{
if
(
block
.
chainid
==
1
)
return
clear
(ptr);
_compat
(ptr)._spacer
=
0
;
}
/// @dev Increments the value at transient `ptr` by 1.
function
inc
(TUint256
storage
ptr
)
internal
returns
(
uint256
newValue
) {
set
(ptr, newValue
=
get
(ptr)
+
1
);
}
/// @dev Increments the value at transient `ptr` by 1.
function
incCompat
(TUint256
storage
ptr
)
internal
returns
(
uint256
newValue
) {
setCompat
(ptr, newValue
=
getCompat
(ptr)
+
1
);
}
/// @dev Increments the value at transient `ptr` by `delta`.
function
inc
(TUint256
storage
ptr
,
uint256
delta
)
internal
returns
(
uint256
newValue
) {
set
(ptr, newValue
=
get
(ptr)
+
delta);
}
/// @dev Increments the value at transient `ptr` by `delta`.
function
incCompat
(TUint256
storage
ptr
,
uint256
delta
)
internal
returns
(
uint256
newValue
) {
setCompat
(ptr, newValue
=
getCompat
(ptr)
+
delta);
}
/// @dev Decrements the value at transient `ptr` by 1.
function
dec
(TUint256
storage
ptr
)
internal
returns
(
uint256
newValue
) {
set
(ptr, newValue
=
get
(ptr)
-
1
);
}
/// @dev Decrements the value at transient `ptr` by `delta`.
function
decCompat
(TUint256
storage
ptr
)
internal
returns
(
uint256
newValue
) {
setCompat
(ptr, newValue
=
getCompat
(ptr)
-
1
);
}
/// @dev Decrements the value at transient `ptr` by `delta`.
function
dec
(TUint256
storage
ptr
,
uint256
delta
)
internal
returns
(
uint256
newValue
) {
set
(ptr, newValue
=
get
(ptr)
-
delta);
}
/// @dev Decrements the value at transient `ptr` by `delta`.
function
decCompat
(TUint256
storage
ptr
,
uint256
delta
)
internal
returns
(
uint256
newValue
) {
setCompat
(ptr, newValue
=
getCompat
(ptr)
-
delta);
}
/// @dev Increments the value at transient `ptr` by `delta`.
function
incSigned
(TUint256
storage
ptr
,
int256
delta
)
internal
returns
(
uint256
newValue
) {
/// @solidity memory-safe-assembly
assembly
{
let
currentValue
:=
tload
(ptr.slot)
newValue
:=
add
(currentValue, delta)
if
iszero
(
eq
(
lt
(newValue, currentValue),
slt
(delta,
0
))) {
mstore
(
0x00
,
0x4e487b71
)
// `Panic(uint256)`.
mstore
(
0x20
,
0x11
)
// Underflow or overflow panic.
revert
(
0x1c
,
0x24
)
}
tstore
(ptr.slot, newValue)
}
}
/// @dev Increments the value at transient `ptr` by `delta`.
function
incSignedCompat
(TUint256
storage
ptr
,
int256
delta
)
internal
returns
(
uint256
newValue
)
{
if
(
block
.
chainid
==
1
)
return
incSigned
(ptr, delta);
ptr
=
_compat
(ptr);
/// @solidity memory-safe-assembly
assembly
{
let
currentValue
:=
sload
(ptr.slot)
newValue
:=
add
(currentValue, delta)
if
iszero
(
eq
(
lt
(newValue, currentValue),
slt
(delta,
0
))) {
mstore
(
0x00
,
0x4e487b71
)
// `Panic(uint256)`.
mstore
(
0x20
,
0x11
)
// Underflow or overflow panic.
revert
(
0x1c
,
0x24
)
}
sstore
(ptr.slot, newValue)
}
}
/// @dev Decrements the value at transient `ptr` by `delta`.
function
decSigned
(TUint256
storage
ptr
,
int256
delta
)
internal
returns
(
uint256
newValue
) {
/// @solidity memory-safe-assembly
assembly
{
let
currentValue
:=
tload
(ptr.slot)
newValue
:=
sub
(currentValue, delta)
if
iszero
(
eq
(
lt
(newValue, currentValue),
sgt
(delta,
0
))) {
mstore
(
0x00
,
0x4e487b71
)
// `Panic(uint256)`.
mstore
(
0x20
,
0x11
)
// Underflow or overflow panic.
revert
(
0x1c
,
0x24
)
}
tstore
(ptr.slot, newValue)
}
}
/// @dev Decrements the value at transient `ptr` by `delta`.
function
decSignedCompat
(TUint256
storage
ptr
,
int256
delta
)
internal
returns
(
uint256
newValue
)
{
if
(
block
.
chainid
==
1
)
return
decSigned
(ptr, delta);
ptr
=
_compat
(ptr);
/// @solidity memory-safe-assembly
assembly
{
let
currentValue
:=
sload
(ptr.slot)
newValue
:=
sub
(currentValue, delta)
if
iszero
(
eq
(
lt
(newValue, currentValue),
sgt
(delta,
0
))) {
mstore
(
0x00
,
0x4e487b71
)
// `Panic(uint256)`.
mstore
(
0x20
,
0x11
)
// Underflow or overflow panic.
revert
(
0x1c
,
0x24
)
}
sstore
(ptr.slot, newValue)
}
}
/*´:°•.°+.*•´.*:˚.°*.˚•´.°:°•.°•.*•´.*:˚.°*.˚•´.°:°•.°+.*•´.*:*/
/*                     INT256 OPERATIONS                      */
/*.•°:°.´+˚.*°.˚:*.´•*.+°.•°:´*.´•*.•°.•°:°.´:•˚°.*°.˚:*.´+°.•*/
/// @dev Returns a pointer to a `int256` in transient storage.
function
tInt256
(
bytes32
tSlot
)
internal
pure
returns
(TInt256
storage
ptr
) {
/// @solidity memory-safe-assembly
assembly
{
ptr.slot
:=
tSlot
}
}
/// @dev Returns a pointer to a `int256` in transient storage.
function
tInt256
(
uint256
tSlot
)
internal
pure
returns
(TInt256
storage
ptr
) {
/// @solidity memory-safe-assembly
assembly
{
ptr.slot
:=
tSlot
}
}
/// @dev Returns the value at transient `ptr`.
function
get
(TInt256
storage
ptr
)
internal
view
returns
(
int256
result
) {
/// @solidity memory-safe-assembly
assembly
{
result
:=
tload
(ptr.slot)
}
}
/// @dev Returns the value at transient `ptr`.
function
getCompat
(TInt256
storage
ptr
)
internal
view
returns
(
int256
result
) {
result
=
block
.
chainid
==
1
?
get
(ptr)
:
int256
(
_compat
(ptr)._spacer);
}
/// @dev Sets the value at transient `ptr`.
function
set
(TInt256
storage
ptr
,
int256
value
)
internal
{
/// @solidity memory-safe-assembly
assembly
{
tstore
(ptr.slot, value)
}
}
/// @dev Sets the value at transient `ptr`.
function
setCompat
(TInt256
storage
ptr
,
int256
value
)
internal
{
if
(
block
.
chainid
==
1
)
return
set
(ptr, value);
_compat
(ptr)._spacer
=
uint256
(value);
}
/// @dev Clears the value at transient `ptr`.
function
clear
(TInt256
storage
ptr
)
internal
{
/// @solidity memory-safe-assembly
assembly
{
tstore
(ptr.slot,
0
)
}
}
/// @dev Clears the value at transient `ptr`.
function
clearCompat
(TInt256
storage
ptr
)
internal
{
if
(
block
.
chainid
==
1
)
return
clear
(ptr);
_compat
(ptr)._spacer
=
0
;
}
/// @dev Increments the value at transient `ptr` by 1.
function
inc
(TInt256
storage
ptr
)
internal
returns
(
int256
newValue
) {
set
(ptr, newValue
=
get
(ptr)
+
1
);
}
/// @dev Increments the value at transient `ptr` by 1.
function
incCompat
(TInt256
storage
ptr
)
internal
returns
(
int256
newValue
) {
setCompat
(ptr, newValue
=
getCompat
(ptr)
+
1
);
}
/// @dev Increments the value at transient `ptr` by `delta`.
function
inc
(TInt256
storage
ptr
,
int256
delta
)
internal
returns
(
int256
newValue
) {
set
(ptr, newValue
=
get
(ptr)
+
delta);
}
/// @dev Increments the value at transient `ptr` by `delta`.
function
incCompat
(TInt256
storage
ptr
,
int256
delta
)
internal
returns
(
int256
newValue
) {
setCompat
(ptr, newValue
=
getCompat
(ptr)
+
delta);
}
/// @dev Decrements the value at transient `ptr` by 1.
function
dec
(TInt256
storage
ptr
)
internal
returns
(
int256
newValue
) {
set
(ptr, newValue
=
get
(ptr)
-
1
);
}
/// @dev Decrements the value at transient `ptr` by 1.
function
decCompat
(TInt256
storage
ptr
)
internal
returns
(
int256
newValue
) {
setCompat
(ptr, newValue
=
getCompat
(ptr)
-
1
);
}
/// @dev Decrements the value at transient `ptr` by `delta`.
function
dec
(TInt256
storage
ptr
,
int256
delta
)
internal
returns
(
int256
newValue
) {
set
(ptr, newValue
=
get
(ptr)
-
delta);
}
/// @dev Decrements the value at transient `ptr` by `delta`.
function
decCompat
(TInt256
storage
ptr
,
int256
delta
)
internal
returns
(
int256
newValue
) {
setCompat
(ptr, newValue
=
getCompat
(ptr)
-
delta);
}
/*´:°•.°+.*•´.*:˚.°*.˚•´.°:°•.°•.*•´.*:˚.°*.˚•´.°:°•.°+.*•´.*:*/
/*                     BYTES32 OPERATIONS                     */
/*.•°:°.´+˚.*°.˚:*.´•*.+°.•°:´*.´•*.•°.•°:°.´:•˚°.*°.˚:*.´+°.•*/
/// @dev Returns a pointer to a `bytes32` in transient storage.
function
tBytes32
(
bytes32
tSlot
)
internal
pure
returns
(TBytes32
storage
ptr
) {
/// @solidity memory-safe-assembly
assembly
{
ptr.slot
:=
tSlot
}
}
/// @dev Returns a pointer to a `bytes32` in transient storage.
function
tBytes32
(
uint256
tSlot
)
internal
pure
returns
(TBytes32
storage
ptr
) {
/// @solidity memory-safe-assembly
assembly
{
ptr.slot
:=
tSlot
}
}
/// @dev Returns the value at transient `ptr`.
function
get
(TBytes32
storage
ptr
)
internal
view
returns
(
bytes32
result
) {
/// @solidity memory-safe-assembly
assembly
{
result
:=
tload
(ptr.slot)
}
}
/// @dev Returns the value at transient `ptr`.
function
getCompat
(TBytes32
storage
ptr
)
internal
view
returns
(
bytes32
result
) {
result
=
block
.
chainid
==
1
?
get
(ptr)
:
bytes32
(
_compat
(ptr)._spacer);
}
/// @dev Sets the value at transient `ptr`.
function
set
(TBytes32
storage
ptr
,
bytes32
value
)
internal
{
/// @solidity memory-safe-assembly
assembly
{
tstore
(ptr.slot, value)
}
}
/// @dev Sets the value at transient `ptr`.
function
setCompat
(TBytes32
storage
ptr
,
bytes32
value
)
internal
{
if
(
block
.
chainid
==
1
)
return
set
(ptr, value);
_compat
(ptr)._spacer
=
uint256
(value);
}
/// @dev Clears the value at transient `ptr`.
function
clear
(TBytes32
storage
ptr
)
internal
{
/// @solidity memory-safe-assembly
assembly
{
tstore
(ptr.slot,
0
)
}
}
/// @dev Clears the value at transient `ptr`.
function
clearCompat
(TBytes32
storage
ptr
)
internal
{
if
(
block
.
chainid
==
1
)
return
clear
(ptr);
_compat
(ptr)._spacer
=
0
;
}
/*´:°•.°+.*•´.*:˚.°*.˚•´.°:°•.°•.*•´.*:˚.°*.˚•´.°:°•.°+.*•´.*:*/
/*                     ADDRESS OPERATIONS                     */
/*.•°:°.´+˚.*°.˚:*.´•*.+°.•°:´*.´•*.•°.•°:°.´:•˚°.*°.˚:*.´+°.•*/
/// @dev Returns a pointer to a `address` in transient storage.
function
tAddress
(
bytes32
tSlot
)
internal
pure
returns
(TAddress
storage
ptr
) {
/// @solidity memory-safe-assembly
assembly
{
ptr.slot
:=
tSlot
}
}
/// @dev Returns a pointer to a `address` in transient storage.
function
tAddress
(
uint256
tSlot
)
internal
pure
returns
(TAddress
storage
ptr
) {
/// @solidity memory-safe-assembly
assembly
{
ptr.slot
:=
tSlot
}
}
/// @dev Returns the value at transient `ptr`.
function
get
(TAddress
storage
ptr
)
internal
view
returns
(
address
result
) {
/// @solidity memory-safe-assembly
assembly
{
result
:=
tload
(ptr.slot)
}
}
/// @dev Returns the value at transient `ptr`.
function
getCompat
(TAddress
storage
ptr
)
internal
view
returns
(
address
result
) {
result
=
block
.
chainid
==
1
?
get
(ptr)
:
address
(
uint160
(
_compat
(ptr)._spacer));
}
/// @dev Sets the value at transient `ptr`.
function
set
(TAddress
storage
ptr
,
address
value
)
internal
{
/// @solidity memory-safe-assembly
assembly
{
tstore
(ptr.slot,
shr
(
96
,
shl
(
96
, value)))
}
}
/// @dev Sets the value at transient `ptr`.
function
setCompat
(TAddress
storage
ptr
,
address
value
)
internal
{
if
(
block
.
chainid
==
1
)
return
set
(ptr, value);
_compat
(ptr)._spacer
=
uint160
(value);
}
/// @dev Clears the value at transient `ptr`.
function
clear
(TAddress
storage
ptr
)
internal
{
/// @solidity memory-safe-assembly
assembly
{
tstore
(ptr.slot,
0
)
}
}
/// @dev Clears the value at transient `ptr`.
function
clearCompat
(TAddress
storage
ptr
)
internal
{
if
(
block
.
chainid
==
1
)
return
clear
(ptr);
_compat
(ptr)._spacer
=
0
;
}
/*´:°•.°+.*•´.*:˚.°*.˚•´.°:°•.°•.*•´.*:˚.°*.˚•´.°:°•.°+.*•´.*:*/
/*                      BOOL OPERATIONS                       */
/*.•°:°.´+˚.*°.˚:*.´•*.+°.•°:´*.´•*.•°.•°:°.´:•˚°.*°.˚:*.´+°.•*/
/// @dev Returns a pointer to a `bool` in transient storage.
function
tBool
(
bytes32
tSlot
)
internal
pure
returns
(TBool
storage
ptr
) {
/// @solidity memory-safe-assembly
assembly
{
ptr.slot
:=
tSlot
}
}
/// @dev Returns a pointer to a `bool` in transient storage.
function
tBool
(
uint256
tSlot
)
internal
pure
returns
(TBool
storage
ptr
) {
/// @solidity memory-safe-assembly
assembly
{
ptr.slot
:=
tSlot
}
}
/// @dev Returns the value at transient `ptr`.
function
get
(TBool
storage
ptr
)
internal
view
returns
(
bool
result
) {
/// @solidity memory-safe-assembly
assembly
{
result
:=
tload
(ptr.slot)
}
}
/// @dev Returns the value at transient `ptr`.
function
getCompat
(TBool
storage
ptr
)
internal
view
returns
(
bool
result
) {
result
=
block
.
chainid
==
1
?
get
(ptr)
:
_compat
(ptr)._spacer
!=
0
;
}
/// @dev Sets the value at transient `ptr`.
function
set
(TBool
storage
ptr
,
bool
value
)
internal
{
/// @solidity memory-safe-assembly
assembly
{
tstore
(ptr.slot,
iszero
(
iszero
(value)))
}
}
/// @dev Sets the value at transient `ptr`.
function
setCompat
(TBool
storage
ptr
,
bool
value
)
internal
{
if
(
block
.
chainid
==
1
)
return
set
(ptr, value);
ptr
=
_compat
(ptr);
/// @solidity memory-safe-assembly
assembly
{
sstore
(ptr.slot,
iszero
(
iszero
(value)))
}
}
/// @dev Clears the value at transient `ptr`.
function
clear
(TBool
storage
ptr
)
internal
{
/// @solidity memory-safe-assembly
assembly
{
tstore
(ptr.slot,
0
)
}
}
/// @dev Clears the value at transient `ptr`.
function
clearCompat
(TBool
storage
ptr
)
internal
{
if
(
block
.
chainid
==
1
)
return
clear
(ptr);
_compat
(ptr)._spacer
=
0
;
}
/*´:°•.°+.*•´.*:˚.°*.˚•´.°:°•.°•.*•´.*:˚.°*.˚•´.°:°•.°+.*•´.*:*/
/*                      BYTES OPERATIONS                      */
/*.•°:°.´+˚.*°.˚:*.´•*.+°.•°:´*.´•*.•°.•°:°.´:•˚°.*°.˚:*.´+°.•*/
/// @dev Returns a pointer to a `bytes` in transient storage.
function
tBytes
(
bytes32
tSlot
)
internal
pure
returns
(TBytes
storage
ptr
) {
/// @solidity memory-safe-assembly
assembly
{
ptr.slot
:=
tSlot
}
}
/// @dev Returns a pointer to a `bytes` in transient storage.
function
tBytes
(
uint256
tSlot
)
internal
pure
returns
(TBytes
storage
ptr
) {
/// @solidity memory-safe-assembly
assembly
{
ptr.slot
:=
tSlot
}
}
/// @dev Returns the length of the bytes stored at transient `ptr`.
function
length
(TBytes
storage
ptr
)
internal
view
returns
(
uint256
result
) {
/// @solidity memory-safe-assembly
assembly
{
result
:=
shr
(
224
,
tload
(ptr.slot))
}
}
/// @dev Returns the length of the bytes stored at transient `ptr`.
function
lengthCompat
(TBytes
storage
ptr
)
internal
view
returns
(
uint256
result
) {
if
(
block
.
chainid
==
1
)
return
length
(ptr);
ptr
=
_compat
(ptr);
/// @solidity memory-safe-assembly
assembly
{
result
:=
shr
(
224
,
sload
(ptr.slot))
}
}
/// @dev Returns the bytes stored at transient `ptr`.
function
get
(TBytes
storage
ptr
)
internal
view
returns
(
bytes
memory
result
) {
/// @solidity memory-safe-assembly
assembly
{
result
:=
mload
(
0x40
)
mstore
(result,
0x00
)
mstore
(
add
(result,
0x1c
),
tload
(ptr.slot))
// Length and first `0x1c` bytes.
let
n
:=
mload
(result)
let
e
:=
add
(
add
(result,
0x20
), n)
if
iszero
(
lt
(n,
0x1d
)) {
mstore
(
0x00
, ptr.slot)
let
d
:=
sub
(
keccak256
(
0x00
,
0x20
), result)
for
{
let
o
:=
add
(result,
0x3c
) }
1
{} {
mstore
(o,
tload
(
add
(o, d)))
o
:=
add
(o,
0x20
)
if
iszero
(
lt
(o, e)) {
break
}
}
}
mstore
(e,
0
)
// Zeroize the slot after the string.
mstore
(
0x40
,
add
(
0x20
, e))
// Allocate memory.
}
}
/// @dev Returns the bytes stored at transient `ptr`.
function
getCompat
(TBytes
storage
ptr
)
internal
view
returns
(
bytes
memory
result
) {
if
(
block
.
chainid
==
1
)
return
get
(ptr);
ptr
=
_compat
(ptr);
/// @solidity memory-safe-assembly
assembly
{
result
:=
mload
(
0x40
)
mstore
(result,
0x00
)
mstore
(
add
(result,
0x1c
),
sload
(ptr.slot))
// Length and first `0x1c` bytes.
let
n
:=
mload
(result)
let
e
:=
add
(
add
(result,
0x20
), n)
if
iszero
(
lt
(n,
0x1d
)) {
mstore
(
0x00
, ptr.slot)
let
d
:=
sub
(
keccak256
(
0x00
,
0x20
), result)
for
{
let
o
:=
add
(result,
0x3c
) }
1
{} {
mstore
(o,
sload
(
add
(o, d)))
o
:=
add
(o,
0x20
)
if
iszero
(
lt
(o, e)) {
break
}
}
}
mstore
(e,
0
)
// Zeroize the slot after the string.
mstore
(
0x40
,
add
(
0x20
, e))
// Allocate memory.
}
}
/// @dev Sets the value at transient `ptr`.
function
set
(TBytes
storage
ptr
,
bytes
memory
value
)
internal
{
/// @solidity memory-safe-assembly
assembly
{
tstore
(ptr.slot,
mload
(
add
(value,
0x1c
)))
if
iszero
(
lt
(
mload
(value),
0x1d
)) {
mstore
(
0x00
, ptr.slot)
let
e
:=
add
(
add
(value,
0x20
),
mload
(value))
let
d
:=
sub
(
keccak256
(
0x00
,
or
(
0x20
,
sub
(
0
,
shr
(
32
,
mload
(value))))), value)
for
{
let
o
:=
add
(value,
0x3c
) }
1
{} {
tstore
(
add
(o, d),
mload
(o))
o
:=
add
(o,
0x20
)
if
iszero
(
lt
(o, e)) {
break
}
}
}
}
}
/// @dev Sets the value at transient `ptr`.
function
setCompat
(TBytes
storage
ptr
,
bytes
memory
value
)
internal
{
if
(
block
.
chainid
==
1
)
return
set
(ptr, value);
ptr
=
_compat
(ptr);
/// @solidity memory-safe-assembly
assembly
{
sstore
(ptr.slot,
mload
(
add
(value,
0x1c
)))
if
iszero
(
lt
(
mload
(value),
0x1d
)) {
mstore
(
0x00
, ptr.slot)
let
e
:=
add
(
add
(value,
0x20
),
mload
(value))
let
d
:=
sub
(
keccak256
(
0x00
,
or
(
0x20
,
sub
(
0
,
shr
(
32
,
mload
(value))))), value)
for
{
let
o
:=
add
(value,
0x3c
) }
1
{} {
sstore
(
add
(o, d),
mload
(o))
o
:=
add
(o,
0x20
)
if
iszero
(
lt
(o, e)) {
break
}
}
}
}
}
/// @dev Sets the value at transient `ptr`.
function
setCalldata
(TBytes
storage
ptr
,
bytes
calldata
value
)
internal
{
/// @solidity memory-safe-assembly
assembly
{
tstore
(ptr.slot,
or
(
shl
(
224
, value.
length
),
shr
(
32
,
calldataload
(value.offset))))
if
iszero
(
lt
(value.
length
,
0x1d
)) {
mstore
(
0x00
, ptr.slot)
let
e
:=
add
(value.offset, value.
length
)
// forgefmt: disable-next-item
let
d
:=
add
(
sub
(
keccak256
(
0x00
,
or
(
0x20
,
sub
(
0
,
shr
(
32
, value.
length
)))),
value.offset),
0x20
)
for
{
let
o
:=
add
(value.offset,
0x1c
) }
1
{} {
tstore
(
add
(o, d),
calldataload
(o))
o
:=
add
(o,
0x20
)
if
iszero
(
lt
(o, e)) {
break
}
}
}
}
}
/// @dev Sets the value at transient `ptr`.
function
setCalldataCompat
(TBytes
storage
ptr
,
bytes
calldata
value
)
internal
{
if
(
block
.
chainid
==
1
)
return
setCalldata
(ptr, value);
ptr
=
_compat
(ptr);
/// @solidity memory-safe-assembly
assembly
{
sstore
(ptr.slot,
or
(
shl
(
224
, value.
length
),
shr
(
32
,
calldataload
(value.offset))))
if
iszero
(
lt
(value.
length
,
0x1d
)) {
mstore
(
0x00
, ptr.slot)
let
e
:=
add
(value.offset, value.
length
)
// forgefmt: disable-next-item
let
d
:=
add
(
sub
(
keccak256
(
0x00
,
or
(
0x20
,
sub
(
0
,
shr
(
32
, value.
length
)))),
value.offset),
0x20
)
for
{
let
o
:=
add
(value.offset,
0x1c
) }
1
{} {
sstore
(
add
(o, d),
calldataload
(o))
o
:=
add
(o,
0x20
)
if
iszero
(
lt
(o, e)) {
break
}
}
}
}
}
/// @dev Clears the value at transient `ptr`.
function
clear
(TBytes
storage
ptr
)
internal
{
/// @solidity memory-safe-assembly
assembly
{
tstore
(ptr.slot,
0
)
}
}
/// @dev Clears the value at transient `ptr`.
function
clearCompat
(TBytes
storage
ptr
)
internal
{
if
(
block
.
chainid
==
1
)
return
clear
(ptr);
_compat
(ptr)._spacer
=
0
;
}
/*´:°•.°+.*•´.*:˚.°*.˚•´.°:°•.°•.*•´.*:˚.°*.˚•´.°:°•.°+.*•´.*:*/
/*                      STACK OPERATIONS                      */
/*.•°:°.´+˚.*°.˚:*.´•*.+°.•°:´*.´•*.•°.•°:°.´:•˚°.*°.˚:*.´+°.•*/
/// @dev Returns a pointer to a stack in transient storage.
function
tStack
(
bytes32
tSlot
)
internal
pure
returns
(TStack
storage
ptr
) {
/// @solidity memory-safe-assembly
assembly
{
ptr.slot
:=
tSlot
}
}
/// @dev Returns a pointer to a stack in transient storage.
function
tStack
(
uint256
tSlot
)
internal
pure
returns
(TStack
storage
ptr
) {
/// @solidity memory-safe-assembly
assembly
{
ptr.slot
:=
tSlot
}
}
/// @dev Returns the number of elements in the stack.
function
length
(TStack
storage
ptr
)
internal
view
returns
(
uint256
result
) {
/// @solidity memory-safe-assembly
assembly
{
result
:=
shr
(
160
,
shl
(
128
,
tload
(ptr.slot)))
// Removes the base offset and stride.
}
}
/// @dev Clears the stack at `ptr`.
/// Note: Future usage of the stack will point to a fresh transient storage region.
function
clear
(TStack
storage
ptr
)
internal
{
/// @solidity memory-safe-assembly
assembly
{
// Clears the length and increments the base pointer by `1 << 128`.
tstore
(ptr.slot,
shl
(
128
,
add
(
1
,
shr
(
128
,
tload
(ptr.slot)))))
}
}
/// @dev Increments the stack length by 1, and returns a pointer to the top element.
/// We don't want to call this `push` as it does not take in an element value.
/// Note: The value pointed to might not be cleared from previous usage.
function
place
(TStack
storage
ptr
)
internal
returns
(
bytes32
topPtr
) {
/// @solidity memory-safe-assembly
assembly
{
topPtr
:=
add
(
0x100000000
,
tload
(ptr.slot))
// Increments by a stride.
tstore
(ptr.slot, topPtr)
topPtr
:=
add
(
mul
(_STACK_BASE_SALT, ptr.slot), topPtr)
}
}
/// @dev Returns a pointer to the top element. Returns the zero pointer if the stack is empty.
/// This method can help avoid an additional `TLOAD`, but you MUST check if the
/// returned pointer is zero. And if it is, please DO NOT read / write to it.
function
peek
(TStack
storage
ptr
)
internal
view
returns
(
bytes32
topPtr
) {
/// @solidity memory-safe-assembly
assembly
{
let
t
:=
tload
(ptr.slot)
topPtr
:=
mul
(
iszero
(
iszero
(
shl
(
128
, t))),
add
(
mul
(_STACK_BASE_SALT, ptr.slot), t))
}
}
/// @dev Returns a pointer to the top element. Reverts if the stack is empty.
function
top
(TStack
storage
ptr
)
internal
view
returns
(
bytes32
topPtr
) {
/// @solidity memory-safe-assembly
assembly
{
topPtr
:=
tload
(ptr.slot)
if
iszero
(
shl
(
128
, topPtr)) {
mstore
(
0x00
,
0xbb704e21
)
// `StackIsEmpty()`.
revert
(
0x1c
,
0x04
)
}
topPtr
:=
add
(
mul
(_STACK_BASE_SALT, ptr.slot), topPtr)
}
}
/// @dev Decrements the stack length by 1, returns a pointer to the top element
/// before the popping. Reverts if the stack is empty.
/// Note: Popping from the stack does NOT auto-clear the top value.
function
pop
(TStack
storage
ptr
)
internal
returns
(
bytes32
lastTopPtr
) {
/// @solidity memory-safe-assembly
assembly
{
lastTopPtr
:=
tload
(ptr.slot)
if
iszero
(
shl
(
128
, lastTopPtr)) {
mstore
(
0x00
,
0xbb704e21
)
// `StackIsEmpty()`.
revert
(
0x1c
,
0x04
)
}
tstore
(ptr.slot,
sub
(lastTopPtr,
0x100000000
))
// Decrements by a stride.
lastTopPtr
:=
add
(
mul
(_STACK_BASE_SALT, ptr.slot), lastTopPtr)
}
}
/*´:°•.°+.*•´.*:˚.°*.˚•´.°:°•.°•.*•´.*:˚.°*.˚•´.°:°•.°+.*•´.*:*/
/*               TRANSIENT REGISTRY OPERATIONS                */
/*.•°:°.´+˚.*°.˚:*.´•*.+°.•°:´*.´•*.•°.•°:°.´:•˚°.*°.˚:*.´+°.•*/
/// @dev Sets the value for the key.
/// If the key does not exist, its admin will be set to the caller.
/// If the key already exist, its value will be overwritten,
/// and the caller must be the current admin for the key.
/// Reverts with empty data if the registry has not been deployed.
function
registrySet
(
bytes32
key
,
bytes
memory
value
)
internal
{
/// @solidity memory-safe-assembly
assembly
{
let
m
:=
mload
(
0x40
)
mstore
(m,
0xaac438c0
)
// `set(bytes32,bytes)`.
mstore
(
add
(m,
0x20
), key)
mstore
(
add
(m,
0x40
),
0x40
)
let
n
:=
mload
(value)
mstore
(
add
(m,
0x60
), n)
for
{
let
i
:=
0
}
lt
(i, n) { i
:=
add
(i,
0x20
) } {
mstore
(
add
(
add
(m,
0x80
), i),
mload
(
add
(
add
(value,
0x20
), i)))
}
if
iszero
(
mul
(
returndatasize
(),
call
(
gas
(), REGISTRY,
0
,
add
(m,
0x1c
),
add
(n,
0x64
),
0x00
,
0x20
)
)
) {
revert
(
0x00
,
returndatasize
()) }
}
}
/// @dev Returns the value for the key.
/// Reverts if the key does not exist.
/// Reverts with empty data if the registry has not been deployed.
function
registryGet
(
bytes32
key
)
internal
view
returns
(
bytes
memory
result
) {
/// @solidity memory-safe-assembly
assembly
{
result
:=
mload
(
0x40
)
mstore
(
0x00
,
0x8eaa6ac0
)
// `get(bytes32)`.
mstore
(
0x20
, key)
if
iszero
(
mul
(
returndatasize
(),
staticcall
(
gas
(), REGISTRY,
0x1c
,
0x24
,
0x00
,
0x20
))) {
revert
(
0x00
,
returndatasize
())
}
// We can safely assume that the bytes will be containing the 0x20 offset.
returndatacopy
(result,
0x20
,
sub
(
returndatasize
(),
0x20
))
mstore
(
0x40
,
add
(result,
returndatasize
()))
// Allocate memory.
}
}
/// @dev Clears the admin and the value for the key.
/// The caller must be the current admin of the key.
/// Reverts with empty data if the registry has not been deployed.
function
registryClear
(
bytes32
key
)
internal
{
/// @solidity memory-safe-assembly
assembly
{
mstore
(
0x00
,
0x97040a45
)
// `clear(bytes32)`.
mstore
(
0x20
, key)
if
iszero
(
mul
(
returndatasize
(),
call
(
gas
(), REGISTRY,
0
,
0x1c
,
0x24
,
0x00
,
0x20
))) {
revert
(
0x00
,
returndatasize
())
}
}
}
/// @dev Returns the admin of the key.
/// Returns `address(0)` if the key does not exist.
/// Reverts with empty data if the registry has not been deployed.
function
registryAdminOf
(
bytes32
key
)
internal
view
returns
(
address
result
) {
/// @solidity memory-safe-assembly
assembly
{
mstore
(
0x00
,
0xc5344411
)
// `adminOf(bytes32)`.
mstore
(
0x20
, key)
if
iszero
(
mul
(
returndatasize
(),
staticcall
(
gas
(), REGISTRY,
0x1c
,
0x24
,
0x00
,
0x20
))) {
revert
(
0x00
,
returndatasize
())
}
result
:=
mload
(
0x00
)
}
}
/// @dev Changes the admin of the key.
/// The caller must be the current admin of the key.
/// The new admin must not be `address(0)`.
/// Reverts with empty data if the registry has not been deployed.
function
registryChangeAdmin
(
bytes32
key
,
address
newAdmin
)
internal
{
/// @solidity memory-safe-assembly
assembly
{
let
m
:=
mload
(
0x40
)
// Cache the free memory pointer.
mstore
(
0x00
,
0x053b1ca3
)
// `changeAdmin(bytes32,address)`.
mstore
(
0x20
, key)
mstore
(
0x40
,
shr
(
96
,
shl
(
96
, newAdmin)))
if
iszero
(
mul
(
returndatasize
(),
call
(
gas
(), REGISTRY,
0
,
0x1c
,
0x44
,
0x00
,
0x20
))) {
revert
(
0x00
,
returndatasize
())
}
mstore
(
0x40
, m)
// Restore the free memory pointer.
}
}
/*´:°•.°+.*•´.*:˚.°*.˚•´.°:°•.°•.*•´.*:˚.°*.˚•´.°:°•.°+.*•´.*:*/
/*                      PRIVATE HELPERS                       */
/*.•°:°.´+˚.*°.˚:*.´•*.+°.•°:´*.´•*.•°.•°:°.´:•˚°.*°.˚:*.´+°.•*/
/// @dev Returns a regular storage pointer used for compatibility.
function
_compat
(TUint256
storage
ptr
)
private
pure
returns
(TUint256
storage
c
) {
/// @solidity memory-safe-assembly
assembly
{
mstore
(
0x04
, _LIB_TRANSIENT_COMPAT_SLOT_SEED)
mstore
(
0x00
, ptr.slot)
c.slot
:=
keccak256
(
0x00
,
0x24
)
}
}
/// @dev Returns a regular storage pointer used for compatibility.
function
_compat
(TInt256
storage
ptr
)
private
pure
returns
(TInt256
storage
c
) {
/// @solidity memory-safe-assembly
assembly
{
mstore
(
0x04
, _LIB_TRANSIENT_COMPAT_SLOT_SEED)
mstore
(
0x00
, ptr.slot)
c.slot
:=
keccak256
(
0x00
,
0x24
)
}
}
/// @dev Returns a regular storage pointer used for compatibility.
function
_compat
(TBytes32
storage
ptr
)
private
pure
returns
(TBytes32
storage
c
) {
/// @solidity memory-safe-assembly
assembly
{
mstore
(
0x04
, _LIB_TRANSIENT_COMPAT_SLOT_SEED)
mstore
(
0x00
, ptr.slot)
c.slot
:=
keccak256
(
0x00
,
0x24
)
}
}
/// @dev Returns a regular storage pointer used for compatibility.
function
_compat
(TAddress
storage
ptr
)
private
pure
returns
(TAddress
storage
c
) {
/// @solidity memory-safe-assembly
assembly
{
mstore
(
0x04
, _LIB_TRANSIENT_COMPAT_SLOT_SEED)
mstore
(
0x00
, ptr.slot)
c.slot
:=
keccak256
(
0x00
,
0x24
)
}
}
/// @dev Returns a regular storage pointer used for compatibility.
function
_compat
(TBool
storage
ptr
)
private
pure
returns
(TBool
storage
c
) {
/// @solidity memory-safe-assembly
assembly
{
mstore
(
0x04
, _LIB_TRANSIENT_COMPAT_SLOT_SEED)
mstore
(
0x00
, ptr.slot)
c.slot
:=
keccak256
(
0x00
,
0x24
)
}
}
/// @dev Returns a regular storage pointer used for compatibility.
function
_compat
(TBytes
storage
ptr
)
private
pure
returns
(TBytes
storage
c
) {
/// @solidity memory-safe-assembly
assembly
{
mstore
(
0x04
, _LIB_TRANSIENT_COMPAT_SLOT_SEED)
mstore
(
0x00
, ptr.slot)
c.slot
:=
keccak256
(
0x00
,
0x24
)
}
}
}
You can’t perform that action at this time.