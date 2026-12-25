"""The 'rest of one partner' rule and its version with parity, whole sizes; 3 and 4 kinds. Same exact test as open_sum_rules.py."""
import open_sum_rules as S
O = (None, 0)
def rest(x, y): return {O} | {(k, t) for k, n in (x, y) for t in range(1, n+1)}
def fine(x, y):
    n = x[1]+y[1]
    return ({O} if n % 2 == 0 else set()) | {(k, t) for k, m in (x, y) for t in range(1, m+1) if (n-t) % 2 == 0}
print('--- below: new rules')
for S.K in (3, 4):
    print('kinds', S.K); S.test('rest of one partner', rest, 9); S.test('the same with parity', fine, 9)
