# A078590: not every term is an integer ($a(7)$ isn't)

**Status as of Nov 26, 2026 (06:20 UTC):** A078590 is $a(1) = a(2) = 1$, $a(n) = (2^{a(n-1)} + 1)/a(n-2)$. The page (read Nov 26) lists six terms,
$$1,\ 1,\ 3,\ 9,\ 171,\ 332572817028187686275682948600327513806149983112761,$$
and asks, unsigned: "Are all terms integers?" It gives no answer and no check. Epoch AI's OEIS Open list carries it as "Every term a(n) is an integer", attributed to Benoit Cloitre (2003), and marks it unsettled. Searches found nothing settling it.

## Counterexample

$a(7) = (2^{a(6)} + 1)/171$ is not an integer, because $19 \nmid 2^{a(6)} + 1$.

### Proof

- **$v_3(a(6)) = 1$.** By lifting the exponent, $v_3(2^{171} + 1) = v_3(2 + 1) + v_3(171) = 1 + 2 = 3$. So $a(6) = (2^{171}+1)/9$ has exactly one factor of 3. In particular $9 \nmid a(6)$.
- **2 has order 18 mod 19.** It's a primitive root ($2^6 = 64 \equiv 7$ and $2^9 = 512 \equiv -1$, so the order is neither 6 nor 9, nor a divisor of them).
- So $2^{a(6)} \equiv -1 \pmod{19}$ exactly when $a(6) \equiv 9 \pmod{18}$. As $a(6)$ is odd, that means exactly when $9 \mid a(6)$, which fails.

Hence $19 \nmid 2^{a(6)} + 1$, so $171 = 9 \cdot 19$ doesn't divide it either (9 does). Concretely $a(6) \equiv 3 \pmod{18}$, $2^{a(6)} + 1 \equiv 9 \pmod{19}$, and $2^{a(6)} + 1 \equiv 9 \pmod{171}$. $\square$

So the sequence has exactly six integer terms, and the answer to the page's question is no.

## Checks

- `verify.gp` (PARI/GP): rebuilds $a(1), \dots, a(6)$ exactly, factors $a(6) = 3 \cdot 19^2 \cdot 571 \cdot 174763 \cdot 160465489 \cdot 19177458387940268116349766612211$, and computes $2^{a(6)} + 1$ mod 171, 19 and 9 by modular powering, plus $v_3$ and the order of 2.
- `check.py` (Python exact integers, separate code): the same residues, $v_3(a(6)) = 1$ and $a(6) \bmod 18 = 3$.
- Not checked in Lean (not installed here). The proof above is three lines and could be formalised directly.

Run from this folder: `gp -q verify.gp` and `python3 check.py`.
