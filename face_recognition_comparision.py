import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# Simulated or researched metrics for comparison (approximated from papers/reports)
models = ['InceptionResNetV1', 'FaceNet', 'ResNet50', 'VGGFace']

# Metrics (dummy/researched values)
accuracy = [0.975, 0.96, 0.93, 0.91]
precision = [0.97, 0.94, 0.92, 0.90]
recall = [0.96, 0.93, 0.90, 0.89]
f1_score = [0.965, 0.935, 0.91, 0.895]
inference_time = [0.025, 0.030, 0.045, 0.050]  # in seconds

# Create a DataFrame for tabular output
metrics_df = pd.DataFrame({
    'Model': models,
    'Accuracy': accuracy,
    'Precision': precision,
    'Recall': recall,
    'F1 Score': f1_score,
    'Inference Time (s)': inference_time
})

# Set seaborn style
sns.set(style="whitegrid")

# Plotting metrics
fig, axs = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('Face Recognition Model Comparison', fontsize=16)

# Accuracy
sns.barplot(x='Model', y='Accuracy', data=metrics_df, ax=axs[0, 0], palette='Blues_d')
axs[0, 0].set_title('Accuracy')

# Precision
sns.barplot(x='Model', y='Precision', data=metrics_df, ax=axs[0, 1], palette='Greens_d')
axs[0, 1].set_title('Precision')

# Recall
sns.barplot(x='Model', y='Recall', data=metrics_df, ax=axs[1, 0], palette='Oranges_d')
axs[1, 0].set_title('Recall')

# Inference Time
sns.barplot(x='Model', y='Inference Time (s)', data=metrics_df, ax=axs[1, 1], palette='Purples_d')
axs[1, 1].set_title('Inference Time')

plt.tight_layout(rect=[0, 0.03, 1, 0.95])
plt.show()

# Display metrics table
metrics_df.style.set_caption("Face Recognition Model Metrics Comparison").format({
    'Accuracy': '{:.3f}',
    'Precision': '{:.3f}',
    'Recall': '{:.3f}',
    'F1 Score': '{:.3f}',
    'Inference Time (s)': '{:.3f}'
})
