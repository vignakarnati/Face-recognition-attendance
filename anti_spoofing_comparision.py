import matplotlib.pyplot as plt
import numpy as np

# Model names
models = ['SilentFaceNet', 'CNN-Baseline', 'DeepPixBiS', 'LBP']

# Dummy metric values based on typical literature (for illustration)
accuracy = [97.8, 92.5, 94.3, 88.0]
far = [0.5, 3.2, 2.0, 5.6]
frr = [0.9, 4.5, 3.1, 6.8]
acer = [(f + r)/2 for f, r in zip(far, frr)]
inference_time = [0.020, 0.050, 0.045, 0.010]  # in seconds

# Create subplots
fig, axs = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('Anti-Spoofing Model Comparison', fontsize=16)

# Accuracy Bar Chart
axs[0, 0].bar(models, accuracy, color='skyblue')
axs[0, 0].set_title('Accuracy (%)')
axs[0, 0].set_ylim(80, 100)
axs[0, 0].grid(True, linestyle='--', alpha=0.6)

# ACER Bar Chart
axs[0, 1].bar(models, acer, color='lightcoral')
axs[0, 1].set_title('Average Classification Error Rate (ACER)')
axs[0, 1].set_ylim(0, 10)
axs[0, 1].grid(True, linestyle='--', alpha=0.6)

# FAR and FRR Line Plot
axs[1, 0].plot(models, far, marker='o', label='FAR (%)', color='green')
axs[1, 0].plot(models, frr, marker='o', label='FRR (%)', color='orange')
axs[1, 0].set_title('FAR vs FRR')
axs[1, 0].set_ylim(0, 10)
axs[1, 0].legend()
axs[1, 0].grid(True, linestyle='--', alpha=0.6)

# Inference Time Bar Chart
axs[1, 1].bar(models, inference_time, color='mediumslateblue')
axs[1, 1].set_title('Inference Time (seconds)')
axs[1, 1].set_ylim(0, 0.06)
axs[1, 1].grid(True, linestyle='--', alpha=0.6)

plt.tight_layout(rect=[0, 0.03, 1, 0.95])
plt.show()
