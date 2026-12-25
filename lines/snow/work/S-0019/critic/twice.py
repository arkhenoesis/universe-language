"""S-0019 critic. The founding program four.py gets "twice" as B @ B from the table of ONE step. What does that number do in worlds where the second time differs?
Invented device, no data. B = 2 x 2 table of the two numbers that are not spared."""
import numpy as np
size = lambda M: np.linalg.svd(M - np.eye(2))[1].min()
quarter = np.array([[0, -1.], [1, 0]])
print("one step a quarter turn: once %.2f, 'twice' by squaring %.2f" % (size(quarter), size(quarter @ quarter)))
for name, second in (("the second time does the same", quarter), ("the second time turns back (a memory)", quarter.T), ("the second time forgets", 0*quarter)):
    print("  ", name, ": really done twice %.2f, by squaring still %.2f" % (size(second @ quarter), size(quarter @ quarter)))
print("real two-level thing, spared exactly, one other number g: largest |g*g - 1| = %.2f" % max(abs(g*g - 1) for g in np.linspace(-1, 1, 2001)))
