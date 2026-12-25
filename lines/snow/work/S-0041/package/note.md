# Self-dual cones with positive, normalised face projections are symmetric

*Draft for checking. The proof was found, checked and rewritten by AI programs of one maker (all the same model, `anthropic/claude-opus-5-6`). No person has checked it. One theorem is quoted, that of Koecher and Vinberg; the rest is proved here.*

## 1. Statement

Let $V$ be a real vector space of finite dimension with inner product $\langle\cdot,\cdot\rangle$. Let $K\subset V$ be a closed convex pointed cone with inner points that is self-dual: $K=\{y:\langle x,y\rangle\ge 0\ \forall x\in K\}$. Let $u$ be an inner point of $K$. For a face $F$ of $K$ let $P_F$ be the orthogonal projection of $V$ onto $\operatorname{span}F$.

**Theorem.** Suppose that for every face $F$ of $K$

- (a) $P_FK\subset K$, and
- (b) $u-P_Fu\in K$.

Then $K$ is the cone of squares of a Euclidean Jordan algebra.

We claim nothing about the place of $u$ in that algebra.

**Why it may matter.** Barnum and Hilgert (arXiv:1904.03753, section 10; J. Lie Theory 30 (2020) 315–344; we read version 1 and the journal version, both in parts) discuss state spaces that are projective and have a self-dual cone. They say this is the same as our (a) and (b); (a) says that every face is self-dual in its span (a "perfect" cone). See also arXiv:1508.03107, Prop. 3.4. Jordan algebra state spaces are examples, and they write that "it is an open question whether they are the only ones." Araki assumed in addition that the projections send pure states to multiples of pure states. In a talk of 1980 (RCP 25, Strasbourg, on numdam) Araki says that without this neither a proof nor a counterexample is known, and that it matters for rank 3 only. (Version 1 of arXiv:1904.03753 speaks of a conjecture of Araki and finds p. 354 of the book of Alfsen and Shultz unclear on this point; in the journal version we did not see these two remarks.) Araki's filters come with a complement; here this is Lemma 1(2). Below, this purity property is not assumed; it is proved (Lemma 8).

**What we searched.** About forty-five searches and page reads in two rounds, some aimed at papers from 2020 to 2026 that drop the purity assumption. We did not go through all works that cite arXiv:1904.03753, and some authors in the field were not searched by name. We found neither a proof nor a counterexample. This is weak evidence, because we could not read the works where an answer is most likely: Araki's journal paper (Commun. Math. Phys. 75, 1980, 1–24), Iochum's book (1984), the book of Alfsen and Shultz (Theorem 9.33, p. 354), and the papers of Barker (1978), Barker and Foran, and Barker and Loewy on such cones.

## 2. Proof

**Notation.** Faces are non-empty; $\{0\}$ and $K$ are faces. $x\le y$ means $y-x\in K$. $F(x)$ is the smallest face that contains $x\in K$, so $F(x)=\{y\in K: y\le cx \text{ for some } c\}$, and $x$ is an inner point of it. $F\vee G$ is the smallest face that contains $F$ and $G$; we also write $e\vee f$ for points. $F^\perp=\{x\in K:x\perp F\}$, a face. $\tau(x)=\langle u,x\rangle$ and $p_F=P_Fu$. As $u$ is inner, there is $\delta>0$ with $\tau(x)\ge\delta|x|$ on $K$. For $x,y\in K$ with $x\perp y$ we have $F(x)\perp F(y)$, because $0\le\langle x',y'\rangle\le cc'\langle x,y\rangle$.

### Lemma 1 (faces)

1. $K\cap\operatorname{span}F=F$, $P_FK=F$, and $F$ is self-dual in $\operatorname{span}F$. The point $p_F$ is inner to $F$.
2. $p_F+p_{F^\perp}=u$ and $F^{\perp\perp}=F$.
3. If $F\subset G$, then $p_G-p_F\in K$. The cone $G$ in $\operatorname{span}G$ with the point $p_G$ again satisfies (a) and (b). The complement of $F$ in $G$ is $G\cap F^\perp$, and $p_{G\cap F^\perp}=p_G-p_F$.
4. If $F\subset G$, then $P_{F^\perp}G\subset G\cap F^\perp$.

*Proof.* (1) If $x=y-z\in K$ with $y,z\in F$, then $x+z\in F$, so $x\in F$. With (a), $P_FK=F$. If $y\in\operatorname{span}F$ is non-negative on $F$, then $\langle y,k\rangle=\langle y,P_Fk\rangle\ge0$ for $k\in K$, so $y\in K\cap\operatorname{span}F=F$. For $0\ne x\in F$, $\langle x,p_F\rangle=\tau(x)>0$; as $F$ is self-dual, $p_F$ is inner to $F$.

(2) $q=u-p_F$ is in $K$ by (b) and orthogonal to $F$, so $q\in F^\perp$. As $p_F\perp F^\perp$, $p_{F^\perp}=P_{F^\perp}(p_F+q)=q$. Let $G=F^{\perp\perp}\supset F$. Then $G^\perp=F^\perp$, so $p_G=u-p_{F^\perp}=p_F$. So the face $F$ contains an inner point of $G$, hence $F\supset G$.

(3) $p_G-p_F=P_G(u-p_F)\in K$ by (b) and (a). Faces of $G$ are faces of $K$, and $P_Fp_G=p_F$; so (a) and (b) hold in $G$. Now use (2) in $G$.

(4) For $y\in G$ and $g\in G^\perp\subset F^\perp$ we have $\langle P_{F^\perp}y,g\rangle=\langle y,g\rangle=0$. So $P_{F^\perp}y\in G^{\perp\perp}=G$. ∎

### Lemma 2 (projective units)

Let $\mathcal P=\{p\in K:u-p\in K,\ \langle p,u-p\rangle=0\}$. Then $\mathcal P$ is compact and $\mathcal P=\{p_F\}$, with $F(p_F)=F$ and $F(p)^\perp=F(u-p)$. For $p\in\mathcal P$, $|p|^2=\tau(p)$; if $p\ne0$, then $|p|\ge\delta$. If $p,q\in\mathcal P$ are orthogonal, then $p+q\in\mathcal P$ and $F(p+q)=F(p)\vee F(q)$.

*Proof.* $|p|^2=\langle p,u\rangle=\tau(p)\ge\delta|p|$, and $|p|^2\le|p||u|$, so $\mathcal P$ is bounded; it is closed. Lemma 1(2) gives $p_F\in\mathcal P$, and $F(p_F)=F$ as $p_F$ is inner to $F$. Conversely let $p\in\mathcal P$, $F=F(p)$. Then $u-p\perp F$, so $p_F=P_Fp=p$, and $F^\perp=F(p_{F^\perp})=F(u-p)$. If $p\perp q$, then $F(q)\subset F(p)^\perp$, so $u-p-q=p_{F(p)^\perp}-p_{F(q)}\in K$ by Lemma 1(3), and $\langle p+q,u-p-q\rangle=0$. A face contains $p+q$ exactly when it contains $p$ and $q$. ∎

### Lemma 3 (spectrum)

Every $a\in V$ is $a=\sum\lambda_ip_i$ with $\lambda_1>\dots>\lambda_k$ and non-zero, mutually orthogonal $p_i\in\mathcal P$ with $\sum p_i=u$, in exactly one way. If $a_n\to a$ and $J$ is an interval whose end points are not values $\lambda_i$ of $a$, then the sum of the units of $a_n$ with values in $J$ converges to the same sum for $a$.

*Proof.* *Existence.* Let $\lambda_1$ be the least $\lambda$ with $\lambda u-a\in K$; it exists, as $u$ is inner and $-u\notin K$. Then $c=\lambda_1u-a$ is not inner, so $C=F(c)\ne K$. Put $F=C^\perp$; then $F^\perp=C$ and $F\ne\{0\}$. Now $a=\lambda_1p_F+a'$ with $a'=\lambda_1p_{F^\perp}-c\in\operatorname{span}F^\perp$. If $F^\perp\neq\{0\}$, go on with $a'$ in $F^\perp$ (Lemma 1(3)). As $\lambda_1p_{F^\perp}-a'=c$ is inner to $F^\perp$, the next value is smaller. The dimension falls, so this ends.

*Uniqueness.* For any such decomposition $c=\lambda_1u-a=\sum_{i\ge2}(\lambda_1-\lambda_i)p_i\in K$, and $\langle\lambda u-a,p_1\rangle<0$ for $\lambda<\lambda_1$. So $\lambda_1$ is the least $\lambda$ above. Also $F(c)=F(u-p_1)$, which fixes $p_1$. Go on in $F(u-p_1)$.

*Convergence.* $|a_n|^2=\sum\lambda_i^2|p_i|^2\ge\delta^2\lambda_i^2$ bounds the values, and there are at most $\dim V$ units. So every subsequence has a further one along which the number of units is constant and all values and units converge. The limit units are in $\mathcal P$, orthogonal, non-zero (Lemma 2) and sum to $u$. After adding units with equal limit values we have the decomposition of $a$, by uniqueness. ∎

We use: $a\in K$ exactly when all $\lambda_i\ge0$ (pair with $p_i$), and then $F(a)=F(\sum_{\lambda_i>0}p_i)$.

### Lemma 4

$\tau$ is locally constant on $\mathcal P$.

*Proof.* For $p,q\in\mathcal P$ let $b=p+q-u=\sum\mu_ip_i$ (Lemma 3) and $\tau_i=\tau(p_i)$. As $-u\le b\le u$, $|\mu_i|\le1$. Let $m$ be the sum of the $p_i$ with $\mu_i>0$. The vectors $p'=2p-u$, $q'=2q-u$, $m'=2m-u$ all have length $|u|$, and $b=(p'+q')/2$. So

$$|p-q|^2=|u|^2-|b|^2=\sum(1-\mu_i^2)\tau_i,\qquad |p-m|^2+|q-m|^2=|u|^2-\langle b,m'\rangle=\sum(1-|\mu_i|)\tau_i .$$

There is $\delta'>0$ such that $|p-q|<\delta'$ forces all $|\mu_i|\ge\frac12$. Otherwise there are pairs with $|p_n-q_n|\to0$ and a value in $(-\frac12,\frac12)$; a limit is $b=2p-u$ with a value in $[-\frac12,\frac12]$, but its values are $\pm1$. For $|p-q|<\delta'$ we get, since $1-|\mu|\le\frac23(1-\mu^2)$ for $\frac12\le|\mu|\le1$,

$$|p-m|^2+|q-m|^2\le\tfrac23|p-q|^2 .$$

Also $\langle p,q\rangle\le\min(\tau(p),\tau(q))$, so $|\tau(p)-\tau(q)|\le\tau(p)+\tau(q)-2\langle p,q\rangle=|p-q|^2$. Let $L\le1$ be the supremum of $|\tau(p)-\tau(q)|/|p-q|^2$ over $0<|p-q|<\delta'$ (if there are no such pairs, we are done). Both $|p-m|$ and $|q-m|$ are below $\delta'$, so going through $m$ gives $L\le\frac23L$. Hence $L=0$. ∎

### Lemma 5 (moving atoms)

An *atom* is a $p_F$ with $F$ an extreme ray. Let $\tau_0$ be the least value of $\tau$ on $\mathcal P\setminus\{0\}$ and $\mathcal A_0=\{p\in\mathcal P:\tau(p)=\tau_0\}$. Both exist and $\mathcal A_0$ is compact, by Lemma 2. Its members are atoms: if $F(p)$ had a proper face $G\ne\{0\}$, then $0<\tau(p_G)<\tau(p)$. For $p\in\mathcal A_0$ let $H=F(p)^\perp$ and let $W_p$ be the orthogonal complement of $\mathbb Rp\oplus\operatorname{span}H$.

**Lemma.** For $p\in\mathcal A_0$, $w\in W_p$ and small $\varepsilon>0$ there are $m_\varepsilon\in\mathcal A_0$ with $m_\varepsilon=p+\varepsilon w+O(\varepsilon^2)$.

*Proof.* If $p=u$, then $W_p=\{0\}$. Else let $a=p+\varepsilon w$, and let $m$ be the sum of its units with values $>\frac12$. The values of $p$ are $1$ and $0$, so $m\to p$ as $\varepsilon\to0$ (Lemma 3). By Lemma 4, $\tau(m)=\tau_0$ for small $\varepsilon$. So $m\in\mathcal A_0$, and $m$ is a single unit of $a$, because two units would give $\tau(m)\ge2\tau_0$. Thus $a=\lambda m+a'$ with $a'\in\operatorname{span}F(m)^\perp$. Put $z=m-p\to0$. Constants in $O(\cdot)$ do not depend on $\varepsilon$; $\lambda$ is bounded.

- $|m|^2=|p|^2$ gives $\langle p,z\rangle=-|z|^2/2$. With $\langle z,u\rangle=0$ we get $\tau(P_Hz)=\langle z,u-p\rangle=|z|^2/2$. By (a), $P_Hz=P_Hm\in K$, so $|P_Hz|\le|z|^2/(2\delta)$.
- $0=P_Ha=\lambda P_Hz+P_Ha'$, so $P_Ha'=O(|z|^2)$.
- For small $\varepsilon$, $|a'|\le2|P_Ha'|$. If not, there are $\varepsilon_n\to0$ with $a'_n\ne0$ and $|P_Ha'_n|<|a'_n|/2$. Pass to a subsequence such that the projections $P_{F(m_n)^\perp}$ converge to some $R$ and $a'_n/|a'_n|\to v$. Then $Rv=v$. By (a), $RK\subset K$, and $\langle Rk,p\rangle=\lim\langle P_{F(m_n)^\perp}k,m_n\rangle=0$ for $k\in K$. So $RK\subset H$ and $v\in RV=R(K-K)\subset\operatorname{span}H$. Hence $|P_Hv|=|v|=1$, a contradiction. So $a'=O(|z|^2)$.
- $\tau_0=\langle a,p\rangle=\lambda(\tau_0-|z|^2/2)+\langle a',p\rangle$, so $\lambda-1=O(|z|^2)$.

Together $\varepsilon w=a-p=z+(\lambda-1)m+a'=z+O(|z|^2)$. As $z\to0$, this gives $|z|\le2\varepsilon|w|$ for small $\varepsilon$, so the error is $O(\varepsilon^2)$. ∎

### Lemma 6 (splitting)

$K$ is an orthogonal direct sum of faces $K_j$, each satisfying (a) and (b) with $p_{K_j}$, such that all atoms of one $K_j$ have the same $\tau$.

*Proof.* Let $e$ span an extreme ray, and let $m$ maximise $\langle e,\cdot\rangle$ on $\mathcal A_0$. Lemma 5 for $w$ and $-w$ gives $\langle e,w\rangle=0$ for all $w\in W_m$. So $e=P_{F(m)}e+P_{F(m)^\perp}e$. Both terms are in $K$, hence multiples of $e$; they are orthogonal, so one is zero. Either $e$ is a multiple of $m$, or the maximum is $0$ and $e\perp\mathcal A_0$. Let $K_1$ be the cone generated by $\mathcal A_0$ and $K_2=K\cap\mathcal A_0^\perp$, a face. $K$ is generated by its extreme rays, so $K=K_1+K_2$, and therefore $K_1=K_2^\perp$ is a face too. The atoms of $K_1$ are those in $\mathcal A_0$. By Lemma 1(3) we can repeat this in $K_2$; the dimension falls. ∎

Every face of $K$ is the sum of its parts in the $K_j$. So scaling the inner product of one $K_j$ by a positive number changes no $P_F$, no $p_F$ and no dual cone, and scales $\tau$. **So from now on all atoms $e$ of $K$ have $\tau(e)=|e|^2=1$**, and Lemma 5 holds for every atom. Let $\mathcal A$ be the compact set of atoms.

Every $p\in\mathcal P$ is a sum of orthogonal atoms: take an atom $e\in F(p)$ and go on with $p-e\in\mathcal P$. Their number is $\tau(p)$. Call $\operatorname{rk}F=\tau(p_F)$ the *rank* of $F$, and let $n=\operatorname{rk}K$. Proper subfaces have smaller rank, faces of rank 1 are rays, and ranks of orthogonal faces add under $\vee$. By Lemma 3, every $a$ is $\sum_{i=1}^n\mu_ie_i$ with $\mu_1\ge\dots\ge\mu_n$ and orthogonal atoms $e_i$ with $\sum e_i=u$.

### Lemma 7 (rank lemma)

$\operatorname{rk}(e\vee f)\le2$ for all atoms $e,f$.

*Proof.* For $n\le2$ there is nothing to show. Let $n\ge3$ and $s(e,f)=\min\{\langle e+f,p\rangle:p\in\mathcal P,\tau(p)=n-2\}$. This is continuous on $\mathcal A\times\mathcal A$. It is $0$ exactly when some $p\in\mathcal P$ with $\tau(p)=n-2$ is orthogonal to $e\vee f$. This means $\operatorname{rk}(e\vee f)\le2$: such a $p$ gives $e\vee f\subset F(u-p)$, of rank $2$; conversely, take $p$ as a sum of $n-2$ orthogonal atoms in $(e\vee f)^\perp$. Suppose $s>0$ somewhere. Let $(e,f)$ be a maximum, $S$ the compact set of minimisers $p$ there, $G=e\vee f$ and $k=\operatorname{rk}G\ge3$.

*First order.* We claim that some $\bar p$ in the convex hull of $S$ has $P_{W_e}\bar p=0=P_{W_f}\bar p$. If not, $0$ is not in the compact convex set $\{(P_{W_e}p,P_{W_f}p):p\in\operatorname{conv}S\}$. By separation there are $w\in W_e$, $w'\in W_f$ with $\langle w+w',p\rangle>0$ for all $p\in S$. Take $e_\varepsilon=e+\varepsilon w+O(\varepsilon^2)$ and $f_\varepsilon=f+\varepsilon w'+O(\varepsilon^2)$ from Lemma 5 and a minimiser $p_\varepsilon$ for this pair. Then

$$\langle e_\varepsilon+f_\varepsilon,p_\varepsilon\rangle=s(e_\varepsilon,f_\varepsilon)\le s(e,f)\le\langle e+f,p_\varepsilon\rangle .$$

So $\langle w+w',p_\varepsilon\rangle\le O(\varepsilon)$. A limit point $p_0$ of $p_\varepsilon$ is in $S$ and has $\langle w+w',p_0\rangle\le0$, a contradiction.

*What this says about $\bar p$.* $\bar p=\alpha e+h$ with $h\in\operatorname{span}F(e)^\perp$. Decompose $h$ in $F(e)^\perp$: by uniqueness in Lemma 3, $e$ lies in the face of the unit of $\bar p$ for the value $\alpha$. In the same way $f$ lies in the face for a value $\beta$. If $\alpha\ne\beta$, then $e\perp f$ and $\operatorname{rk}G=2$, which is excluded. So $G$ lies in the face $E$ of one unit $p_E$ of $\bar p$. The other units are orthogonal to $E$, and $P_Gp_E=p_G$. Hence $P_G\bar p=\alpha p_G$.

*Second description.* Write $a=e+f=\sum\mu_ie_i$ as above. As $F(a)=G$, exactly $k$ of the $\mu_i$ are positive, and their $e_i$ sum to $p_G$. Let $\theta=\mu_3>0$. For $p\in\mathcal P$ of rank $n-2$ let $c_i=\langle e_i,p\rangle\in[0,1]$; then $\sum c_i=n-2$ and

$$\langle a,p\rangle-\sum_{i\ge3}\mu_i=\sum_{i\le2}(\mu_i-\theta)c_i+\sum_{i\ge3}(\theta-\mu_i)(1-c_i)\ge0 .$$

Equality occurs, for $p=\sum_{i\ge3}e_i$. So $p\in S$ exactly when $c_i=1$ if $\mu_i<\theta$ and $c_i=0$ if $\mu_i>\theta$. Let $p_<$, $p_\theta$, $p_>$ be the sums of the $e_i$ with $\mu_i<\theta$, $=\theta$, $>\theta$. For $p\in S$: $c_i=1$ means $e_i\perp u-p$, so $e_i\in F(p)$. Hence $p-p_<\in K$ by Lemma 1(3), and it is orthogonal to $p_<$ and $p_>$, so it lies in $E_\theta=F(p_\theta)$. This passes to convex combinations: $\bar p=p_<+g$ with $g\in E_\theta\subset G$.

*Comparison.* $p_<=(u-p_G)+r$, where $r$ is the sum of the $e_i$ with $0<\mu_i<\theta$. So $\alpha p_G=P_G\bar p=r+g$, and $\bar p=(u-p_G)+\alpha p_G$. Applying $\tau$: $n-2=(n-k)+\alpha k$, so $\alpha=1-2/k\in(0,1)$. If $e_i$ occurs in $r$, pairing with $e_i$ gives $\alpha=1$, as $e_i\perp E_\theta$. So $r=0$ and $p_G=g/\alpha\in E_\theta$. Thus $G=E_\theta$, $a=\theta p_G$, and $\theta k=\tau(a)=2$. Then $|a|^2=\theta^2k=4/k$. But $|a|^2=2+2\langle e,f\rangle\ge2$. So $k\le2$, a contradiction. ∎

### Lemma 8 (covering, purity)

For a face $F$ and an atom $e$: $\operatorname{rk}(F\vee e)\le\operatorname{rk}F+1$, and $P_Fe$ is $0$ or a positive multiple of an atom.

*Proof.* Induction on $\operatorname{rk}F$; rank $0$ is trivial. Take an atom $f\in F$. If $f=e$, we are done. Else $\operatorname{rk}(e\vee f)=2$ by Lemma 7, so $g=p_{e\vee f}-f$ is an atom orthogonal to $f$, and $e\vee f=f\vee g$. Let $F'=F\cap F(f)^\perp$, of rank $\operatorname{rk}F-1$. Then $F=f\vee F'$ and $F\vee e=f\vee(F'\vee g)$ with $F'\vee g\perp f$. So its rank is $1+\operatorname{rk}(F'\vee g)\le1+\operatorname{rk}F$.

By Lemma 1(4) with $G=F\vee e$, $P_{F^\perp}e$ lies in $G\cap F^\perp$, a face of rank at most $1$. As $F=F^{\perp\perp}$, the same holds for $P_F$. ∎

### Lemma 9 (rank 2)

If $\operatorname{rk}G=2$, then $G=\{cp_G+v:v\in\operatorname{span}G,\ v\perp p_G,\ c\ge0,\ |v|^2\le2c^2\}$.

*Proof.* Let $0\ne v\in\operatorname{span}G$, $v\perp p_G$. Then $v$ is no multiple of $p_G$, so its decomposition in $G$ is $v=\lambda x+\lambda'x'$ with atoms $x\perp x'$, $x+x'=p_G$, $\lambda>\lambda'$. From $\tau(v)=\langle v,p_G\rangle=0$ we get $\lambda'=-\lambda$, so $|v|^2=2\lambda^2$. The values of $cp_G+v$ are $c\pm\lambda$, so it is in $G$ exactly when $c\ge\lambda$. ∎

### Lemma 10 (flows)

For a face $F\ne\{0\},K$ let $D=P_F-P_{F^\perp}$. Then $\exp(sD)K=K$ for all real $s$.

*Proof.* It is enough that $\exp(sD)e\in K$ for every atom $e$ and all $s$; the inverse is $\exp(-sD)$. If $e\in F$ or $e\in F^\perp$, it is multiplied by $e^{\pm s}$. Else $P_Fe\ne0\ne P_{F^\perp}e$ (for instance, $P_Fe=0$ means $e\in F^\perp$). By Lemma 8, $P_Fe=\alpha x$ and $P_{F^\perp}e=\alpha'x'$ with atoms $x\perp x'$ and $\alpha,\alpha'>0$. Now $\alpha+\alpha'=\langle e,p_F+p_{F^\perp}\rangle=1$, and $\langle e,x+x'\rangle=\alpha+\alpha'=1$. So $e\perp u-x-x'$, and $e\in G=x\vee x'$, a face of rank 2. Write $e=\alpha x+\alpha'x'+w$; then $P_Fw=P_{F^\perp}w=0$ and

$$\exp(sD)e=\alpha e^sx+\alpha'e^{-s}x'+w\in\operatorname{span}G .$$

By Lemma 9, $\beta x+\beta'x'+w$ with $\beta,\beta'\ge0$ is in $G$ exactly when $\frac12(\beta-\beta')^2+|w|^2\le\frac12(\beta+\beta')^2$, that is, $|w|^2\le2\beta\beta'$. This holds for $(\alpha,\alpha')$, and the product $\alpha e^s\cdot\alpha'e^{-s}$ does not depend on $s$. ∎

### End of the proof

If $n=1$, $K$ is a ray, the cone of squares of $\mathbb R$. Let $n\ge2$. For an atom $e$ let $D_e$ be the $D$ of $F(e)$. The map $\exp(\frac s2(D_e+1))$ keeps $K$, sends $e$ to $e^se$ and fixes $\operatorname{span}F(e)^\perp$. An inner point of $K$ is $x=\sum\lambda_ie_i$ with orthogonal atoms, $\sum e_i=u$ and all $\lambda_i>0$. The product of these maps for $e_i$ with $s=\ln\lambda_i$ sends $u$ to $x$. So the linear automorphisms of $K$ act transitively on its interior.

**Koecher-Vinberg theorem (quoted).** *An open convex cone in a real inner product space of finite dimension that is self-dual, and on which its linear automorphisms act transitively, is the interior of the cone of squares of a Euclidean Jordan algebra.*

References: M. Koecher, Amer. J. Math. 79 (1957) 575–596; E. B. Vinberg, Soviet Math. Dokl. 1 (1960/61) 787–790; textbook: J. Faraut and A. Korányi, *Analysis on Symmetric Cones*, Oxford 1994. (We saw the statement in online summaries, not in these texts; the references are from memory.) $K$ is the closure of its interior, and the theorem follows. ∎

**Remark (a small case).** If $K$ is polyhedral, $\mathcal P$ is finite. So $W_m=\{0\}$ in Lemma 5, every atom splits off in Lemma 6, and $K$ is an orthant.

## 3. Neither condition can be dropped

In dimension 3, a cone of squares is an orthant or a cone over an ellipse. Neither example is one. Take $V=\mathbb R^3$ and $u=(0,0,1)$.

- **(b) without (a).** The cone over a regular pentagon with vertices $(\cos\frac{2\pi j}5,\sin\frac{2\pi j}5,h)$, $h^2=\cos\frac\pi5$, is self-dual and satisfies (b). *Why (a) fails:* by Lemma 1(1) a two-dimensional face would have to be a right angle, but its angle is about $51.8^\circ$.
- **(a) without (b).** The cone over the region $B$ in the plane $z=1$ given by $|x|^3+|y|^3\le1$ for $y\ge0$ and $|x|^{3/2}+|y|^{3/2}\le1$ for $y\le0$. It is self-dual: $3$ and $\frac32$ are conjugate exponents, so the polar of $B$ is $-B$. It is strictly convex with one tangent line at each boundary point, so its proper faces are $\{0\}$ and rays, and (a) is automatic. *Why (b) fails:* for $u$ on the axis, (b) says $r(v)\,r(-v)\ge1$ for the radius $r$ of $B$ in every direction $v$, but for $v=(2,1)$ the product is about $0.98$. By the theorem, (b) then fails for every other inner point $u$ too.

## 4. What we ask you

1. **Is it known?** Is the theorem, or a counterexample, in print, for instance in one of the works we could not read?
2. **Is a step wrong?** Please look first at Lemma 5 (moving atoms; the limit $R$ of projections) and at Lemma 7 (the rank lemma; the first-order step and the comparison).
3. **Is this the question that was meant to be open?** Are (a) and (b) with self-duality exactly the hypotheses meant in arXiv:1904.03753 and in Araki's question, or did we assume more?
