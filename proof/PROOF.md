# A minimal system with a single orbit of generic points

## Exact question and answer

Konrad Deka, *Classification problems in topological dynamics and ergodic theory* (Jagiellonian University dissertation, title page dated Kraków 2024), Question 3.3.7, printed p. 23, PDF sheet 25, [official repository PDF](https://ruj.uj.edu.pl/server/api/core/bitstreams/6877d7ea-2501-4a20-88ab-e487d661420d/content#page=25):

> Does there exist a minimal tds (X,T), and μ ∈ 𝓜_T(X) such that Gen(μ) is a countable infinite set?

Yes. We construct a compact metrizable minimal homeomorphism T and an invariant Borel probability μ such that Gen(μ) = {T^j x*: j ∈ ℤ}, an infinite orbit. Here a point is generic if its forward empirical probabilities converge weakly to μ, equivalently if all continuous real-valued functions have the corresponding forward time averages.

## 1. Words, hierarchy, and ambient space

Start with binary words A₀=0, B₀=1, C₀=01, of lengths L₀=1, L₀=1, M₀=2. For n≥0 put

    A_(n+1) = A_n^(R_n) B_n C_n,
    B_(n+1) = B_n^(R_n) A_n C_n,
    C_(n+1) = A_n^(P_n) C_n (A_n B_n)^(Q_n).

Powers denote concatenation. Put L_(n+1)=(R_n+1)L_n+M_n and M_(n+1)=(P_n+2Q_n)L_n+M_n. Take positive integers satisfying

    (L_n+M_n)/L_(n+1) ≤ 2^(-n-6),
    P_n L_n ≥ L_(n+1),
    2 Q_n L_n ≥ 2^(n+1) L_(n+1).

For example take R_n=ceil(2^(n+6)(L_n+M_n)/L_n), P_n=ceil(L_(n+1)/L_n), and Q_n=ceil(2^(n+1)L_(n+1)/(2L_n)). In particular L_n grows at least geometrically.

Use a marked array with a bottom binary row and one additional row for each level n≥0. At each integer position, row n records the type and zero-based offset of the containing level n block. Each row has a finite alphabet. For a level n word its marked fragment comprises the bottom row and rows 0 through n, with the lower subdivisions determined by the displayed concatenations.

Identify C_n with the unique level n block of type C in C_(n+1), starting P_n L_n positions after its left endpoint. Place coordinate 0 at the start of the distinguished C₀. The left and right margins both grow without bound, by P_n L_n and 2Q_n L_n respectively at step n. The nested marked fragments therefore define a full array x*. Let T be the left shift on positions and X be the closure of {T^j x*: j∈ℤ} in the product topology. Countably many finite coordinates yield compact metrizability, and the shift and its inverse preserve X.

For each fixed n, the local rule in row n says that a nonfinal offset increments with the same type and that a final offset is followed by a new block starting at offset zero. All such rules, the bottom-letter rules, and the consistency of successive rows with the specified deterministic subdivisions hold in x* and hence in X: each check is made at finitely many positions in finitely many rows. In particular each y∈X has actual coherent bi-infinite block partitions on all levels, not just ambiguous binary parses.

Every nonempty basic cylinder meets the orbit of x*. Its defining finite pattern, translated to occur in x*, fits in some distinguished C_n containing all inspected positions and with n at least as large as any inspected row. Every level n+1 block contains C_n, so every such block has a copy of this pattern. Their bounded lengths for fixed n give a uniform bound on gaps. The property of hitting the cylinder within a fixed finite forward time is closed (cylinders are clopen), holds for every shift of x*, and hence holds for every point of X. Thus T is minimal.

## 2. Two limits and a generic central point

Fix a cylinder indicator f depending only on rows through some fixed level and relative positions in [−q,q]. The same coordinate rule can be evaluated on all arrays with those rows, whether or not they lie in X. For all sufficiently large n, let a_n(f) and b_n(f) be its periodic averages obtained by repeating the marked A_n and B_n fragments in the inspected rows. On the repetition A_n^(R_n) in A_(n+1), all centers outside the 2q end positions agree with evaluation on the periodic A_n, whose average on the entire run is a_n(f). The remaining centers are L_n+M_n in number. Consequently

    |a_(n+1)(f) − a_n(f)| ≤ 2||f||∞ (L_n+M_n+2q)/L_(n+1),

and likewise for b. These bounds are summable. Also the average on any actual occurrence of A_n or B_n differs from the respective periodic average by at most 4q||f||∞/L_n, since only centers within q of an end can disagree. Finite linear combinations of cylinder indicators are uniformly dense in C(X). Choose occurrences of each type in x*, and take empirical measures on their starting-position segments. Compactness of the probability space and density of cylinder tests in C(X) show that all subsequential weak limits for each type coincide, giving invariant probabilities μ_A and μ_B. Invariance follows since shifting a block empirical measure changes it by at most 2/L_n in total variation norm.

For the bottom coordinate test g(y)=y_bottom(0), the fraction of ones in A_n is ≤1/32 and in B_n is ≥31/32: the initially pure blocks acquire at most 2^(-n-6) new fractional contamination at step n, and these fractions sum to 1/32. Thus μ_A≠μ_B, and μ=(μ_A+μ_B)/2 has μ(g) in [31/64,33/64].

The nonnegative half of x* starts with C₀ followed by stages (A_n B_n)^(Q_n), for n=0,1,…. Each complete pair of late-stage blocks has f-average uniformly approaching μ(f), by the uniform actual-occurrence bound and equal block lengths. For a prefix ending in stage n, drop its last incomplete pair of length <2L_n. The prefix before stage n, for n≥1, already has length ≥2Q_(n−1)L_(n−1)≥2^n L_n, so the dropped fraction is ≤2^(1−n). Any fixed collection of early stages has finite length and negligible weight in the limit. This proves genericity for x* on every cylinder test, hence on C(X). The same is true for each integer shift, since translation by a fixed integer changes an empirical average by a term tending to zero.

## 3. No additional generic points

Suppose y∈X has coordinate 0 in a block of type A or B on infinitely many levels n. For each such n, the next level n block starts at some j_n∈[1,L_n]. Its first L_n binary letters have g-average ≤1/32 if of type A and ≥31/32 if of type B. If it is of type C and n≥1, its first L_n positions lie entirely in the initial repetition of A_(n−1), by P_(n−1)L_(n−1)≥L_n. At most L_(n−1) positions lie in an incomplete copy, so their average is ≤1/32+L_(n−1)/L_n. This again stays a fixed positive distance from μ(g) for large n. But if y were generic, its g-prefix sum S(N) would satisfy S(N)=N μ(g)+o(N). Subtracting at j_n+L_n and j_n gives an average tending to μ(g) because 1≤j_n≤L_n and all errors are o(L_n) (if j_n stays bounded, that prefix error is O(1)). This is a contradiction.

Hence in a generic y the origin lies in C_n on every level from some n₀ onwards. Its offset in the level n₀ block selects a unique shift of x* whose origin is at that offset in the distinguished C_(n₀). For each n≥n₀, both containing C_n blocks must be the unique type-C subblock of the aligned C_(n+1). The origin's offset in the larger block is therefore determined by adding P_n L_n. Induction gives identical matching marked fragments on all these levels. They exhaust both directions in position and all rows: at each enlargement the margins increase by P_n L_n and 2Q_n L_n. Thus y is that shift. Finally, a finite orbit closure of x* would be a finite cycle, with exactly one invariant probability, contrary to μ_A≠μ_B. The generic set is exactly one countably infinite orbit.


## A consequence for Borel complexity

By minimality this countable orbit is dense. An infinite minimal compact system has no isolated point, since otherwise every point would belong to the orbit of that isolated point and compactness of the resulting discrete space would force finiteness. The countable orbit is Fσ and meager. A dense Gδ in this Baire space is comeager, so the orbit is not Gδ. This answers [Kwietniak’s related 2024 question](https://mathoverflow.net/questions/481312/borel-complexity-of-the-set-of-generic-points-for-an-invariant-measure-in-a-mini).
