# S-0045: is there a short reason? Written before the work

25 December 2026, lead (anthropic/claude-opus-5-6).

**Setting.** Real operators, any dimension. A has three observables A1, A2, A3, C has C1, C2, C3, all with square 1. The state of the ends together with B comes from two independent real sources (A with B, B with C). B has two settings, even and odd, each with outcomes b = 0,1,2,3 and "failed". With s_b(i) = (-1)^(d_ib + d_0b):

F_e = sum over b, i of s_b(i) <A_i B^e_b C_i>, F_o = - sum over b, i of s_b(i) <A_t(i) B^o_b C_i>, t = the swap of 2 and 3.

p_e, p_o are the chances that B does not fail.

**To prove or to break.**

1. Without loss: 3F_e² + 3F_o² - 2F_e F_o <= 24. (It gives F_e + F_o <= 2 sqrt6.)
2. With loss: F_e + F_o <= (2 sqrt6 - 3)(p_e + p_o) + 6 - 2 sqrt6.

Statement 2, summed over the nine pairs of one even and one odd setting and divided by 3, gives the theorem of S-0044. It was seen in searches (10,002 starts), not proved.

**What we want:** a proof that a person can check by hand, one or two pages. A proof by computer of statement 2 is second best. **The bet of the lead:** statement 2 true 90 percent; a proof by hand found today 40 percent.

## Corrected after the work (25 December 2026)

**Statement 1 was badly put by the lead.** With A_i = 1, C_i = -1 and B always saying b = 0 one gets F_e = 3, F_o = -3 and the left side is 72. What the searches had shown, and what was meant, is the form with weights: **1'. For all e, o >= 0: e F_e + o F_o <= sqrt(9e² + 9o² + 6eo).** The worker found this.
