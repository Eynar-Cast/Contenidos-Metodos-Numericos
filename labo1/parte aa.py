import numpy as np

# float64
u64 = 1.0
while 1.0 + u64 > 1.0:
    u64 = u64 / 2.0
u64 = u64 * 2.0
print("eps64 =", u64, " | teorico =", 2**-52)

# float32
u32 = np.float32(1.0)
while np.float32(1.0) + u32 > np.float32(1.0):
    u32 = np.float32(u32 / 2.0)
u32 = np.float32(u32 * 2.0)
print("eps32 =", u32, " | teorico =", 2**-23)
