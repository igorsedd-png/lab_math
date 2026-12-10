# -*- coding: utf-8 -*-
import math
import matplotlib.pyplot as plt

x = [i * 0.1 for i in range(-63, 63)]
y = [math.sin(v) for v in x]

plt.plot(x, y, label="sin(x)", color="blue")
plt.axhline(0, color="gray", lw=0.5)
plt.axvline(0, color="gray", lw=0.5)
plt.legend()
plt.grid(True)
plt.title("y = sin(x)")
plt.show()
