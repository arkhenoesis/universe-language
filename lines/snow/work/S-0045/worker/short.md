# S-0045, worker: a short reason

**Verdict**

- **1 as written: REFUTED**, trivially. A_i=1, C_i=-1, B always says b=0: F_e=3, F_o=-3, the left side is 72.
- **1', for all weights e,o>=0: e F_e + o F_o <= sqrt(9e²+9o²+6eo): PROVED BY HAND** (part A). So F_e+F_o <= 2 sqrt6, and the ellipse holds whenever F_e<=3F_o and F_o<=3F_e.
- **2, if the C_i commute with each other (or the A_i): PROVED BY HAND** (part B).
- **2 with a weaker constant, all models: PROVED BY HAND** (part C): F_e+F_o <= (sqrt6-d)(p_e+p_o)+2d with d=0.74403. Statement 2 has d=3-sqrt6=0.55051.
- **2 in general: OPEN.** No certificate either.

For six settings: F <= 6 sqrt6 without loss now has a proof of half a page. With loss, part C gives F <= 6 sqrt6 P + 4.4642 (1 - P); S-0044 has 3.3031.

## Notation

rho=rho_A x rho_C is the real state of the ends. B's outcome b leaves the part s_b=sqrt(rho) E_b sqrt(rho), with E_b >= 0 real and sum E_b <= 1. For real matrices put

<X, Y> = tr(sqrt(rho) X sqrt(rho) Y), |X|² = <X, X>.

- **(i)** <X, Y> >= 0 if X, Y >= 0. **(ii)** <X, 1> = tr(rho X). **(iii)** |X|² <= tr(rho X²) for symmetric X.

x_i=A_i C_i, y_i=-A_t(i) C_i. The sign patterns s_b are (---), (-++), (+-+), (++-); their product is -1. F_e=sum_b <E_b, sum_i s_b(i) x_i>. F_o is the same with y_i and its own E_b.

## Part A: no loss

1. (x2+x3)²=2 + {x2,x3} and (x2 - x3)²=2 - {x2,x3} commute. Put u=(|x2-x3| - |x2+x3|)/2, v=(|x2-x3| + |x2+x3|)/2. They commute, and **u²+v²=2**.
2. The four scores obey: patterns (+-+), (++-): at most x1+|x2-x3|=x1+u+v. Patterns (---), (-++): at most -x1+|x2+x3|=-x1 - u+v. Let E+ and E- be the sums of the two pairs, G=E+ - E-. Then

   F_e <= <G, x1+u> + <1, v>.
3. By (i), |G|² <= |E+ + E-|²=1. By Cauchy-Schwarz and (iii), with U=tr(rho u²) and k=<x1, u>:

   F_e <= sqrt(1+U+2k)+sqrt(2 - U).
4. **Here real numbers enter.** Let Z=A2A3, W=C2C3. Then x2x3=ZW and y2y3=Z^-1 W. So u=sum c_n Z^n W^n and u_o=sum c_n Z^-n W^n with the same c_n (one polynomial serves both). Transposition gives tr(rho_A Z^n)=tr(rho_A Z^-n), and tr(sqrt(rho_A) A1 sqrt(rho_A) Z^n) is also the same for n and -n. As rho is a product, U_o=U. As y1=-x1, **k_o=-k**. The same holds for any function g: <y1, g(u_o)> = -<x1, g(u)>.
5. So e F_e+o F_o <= e sqrt(P)+o sqrt(Q)+(e+o) sqrt(V), with P=1+U+2k, Q=1+U-2k, V=2-U. Now **P+Q+2V=6**. Cauchy-Schwarz: at most sqrt6 · sqrt(e²+o²+(e+o)²/2)=sqrt(9e²+9o²+6eo). **QED**

(For the ellipse take (e,o)=the gradient (6F_e - 2F_o, 6F_o - 2F_e). Both must be >= 0.)

## Part B: loss, C commuting

If the C_i commute, split C into their common eigenspaces. This keeps F, p and the product form, and everything is linear in the blocks. So let C_i=c_i=+-1. Now s_b, s'_b are the parts of rho_A for even and odd, S=sum s_b, S'=sum s'_b (both <= rho_A).

1. F_e+F_o=sum_i tr(A_i H_i) <= sum_i ||H_i||_1, where H_i=sum_b (+-) s_b+sum_b (+-) s'_b. For fixed b, b' the product of the three relative signs is -1, so the **three relative signs add up to 1 or -3**.
2. Let r=sqrt(2/3) and W=(2-2r) rho_A+(2r-1)(S+S'). Then 3 tr W=6 - 2 sqrt6+(2 sqrt6 - 3)(p_e+p_o): exactly the line of statement 2.
3. Put [X, Y]=tr(W^-1/2 X W^-1/2 Y). It is >= 0 for X, Y >= 0, [W, W]=tr W, and ||H||_1² <= tr W · [H, H].
4. By 1: sum_i [H_i, H_i] <= 3[S,S]+3[S',S']+2[S,S'].
5. Let N=rho_A - S, N'=rho_A - S' (failed parts, >= 0). Then W=r(S+S')+(1-r)(N+N') and S - S'=N' - N. With 3r²=2 one finds

   3[W,W] - 3[S,S] - 3[S',S'] - 2[S,S']=12r(1-r)([S,N]+[S',N'])+12(1-r)²[N,N'] >= 0.
6. So sum ||H_i||_1 <= sqrt(tr W) · sqrt3 · sqrt(3 tr W)=3 tr W. **QED**

Check of 5: the left side is 6r(1-r)(S+S')(N+N')+3(1-r)²(N+N')² - (S-S')². Write (S-S')² as 6r(1-r)(S-S')(N'-N)+3(1-r)²(N'-N)²; the two weights add up to 3 - 3r²=1.

## Part C: loss, all models

1. Let g be a function on [-1,1], g=g(u). |sqrt(r) x1 - (G - g)/sqrt(r)|² >= 0 and |x1| <= 1 give

   <G, x1> <= r/2+<x1, g> + |G - g|²/(2r).

   With loss |G|² <= |E+ + E-|² <= p_e by (i) and (iii), so |G - g|² <= p_e - 2<G, g> + tr(rho g²).
2. Put this into A2, sorted by E+, E- and N=1 - E+ - E-:

   F_e <= <x1,g> + <E+, r/2+(1-g)²/(2r)+u+v> + <E-, r/2+(1+g)²/(2r) - u+v> + <N, r/2+g²/(2r)>.
3. Let R(u)=2r(sqrt6 - u - v) - r². Choose g odd, g(u)=max(0, 1 - sqrt(R(u))) for u >= 0. The first two brackets are <= sqrt6 if (1-g)² <= R(u) and (1+g)² <= R(-u).
   - g=0 for u >= 0: R(-u) >= 10/3 - 4/sqrt3 > 1.
   - g=1 - sqrt(R(u)): we need sqrt(R(u))+sqrt(R(-u)) >= 2. Squared twice, this follows from (8/3)(v - sqrt(3/2))² >= 0.
   - For u < 0 exchange the two conditions.
4. u+v grows on [0,1], so |g| <= g(1)=1 - sqrt(10/3 - 4r)=0.74049. The last bracket is <= d=r/2+g(1)²/(2r)=0.74403.
5. F_e <= <x1,g> + sqrt6 p_e+d(1 - p_e). Add F_o; the terms with g cancel by A4. **QED**

## What failed

- **Statement 2 in general.** After step A2 it still seems true (`lossrelax.py`: excess at most 1e-15). But one g(u) cannot give it. At u = 1/sqrt2, with this r, the two conditions force g = 1/sqrt3 = 0.577, and a failed part with x1 = -1 needs g <= 0.551. Terms with three x1 seem to be needed.
- **Part B for general C.** It uses [S, S'] >= 0. In general S' appears partially transposed, and then this can fail.
- **A certificate of the S-0044 kind for the pair** (one X built from words in A times words in C). Numbers for the goal 2.44949 without loss: 2.598 (words up to 2), 2.50296 (up to 3), 2.50295 (up to 4, 208 words, solver accuracy about 1e-6). With loss, goal 0.5505: 0.699, 0.6372, 0.6372. So I made no exact certificate. Part A is of another kind: it uses sqrt(rho).
- Why these numbers stop at 2.503 is not explained. A state that is only invariant under partial transposition, not a product, could do it; `ppt.py` found none up to 3x3.

## Checks

- `check_hand.py`: 3,000 random real models, any rho: A2, A4 (to 5e-9), 1' and part C hold. For part C these models stay far from the bound.
- `check_const.py`: part B, 20,000 cases, smallest slack -1e-12 (rounding).
- `check_loss.py`: the brackets of part C on a fine grid.
- `seesaw.py`: best models reach 2 sqrt6 and pass neither it nor the bound of part C.

Not checked: nobody else has read the proofs. No literature was searched. Finite dimension is assumed.
