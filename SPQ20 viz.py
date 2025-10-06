import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle
import matplotlib.colors as mcolors

# Create figure and axis
fig, ax = plt.subplots(figsize=(12, 10))

# Define the grid (10x10 for Sten scores 1-10)
x = np.arange(1, 11)  # Confidence & Resilience (X-axis)
y = np.arange(1, 11)  # Achievement & Competitiveness (Y-axis)

# Create coordinate matrices for the grid
X, Y = np.meshgrid(x, y)

# Create custom color gradient: Red -> Yellow -> Green
# Low-Low: Red, High-High: Green
colors = np.zeros((10, 10, 3))
for i in range(10):
    for j in range(10):
        # Normalize coordinates to [0,1]
        norm_i = i / 9.0  # Confidence (X)
        norm_j = j / 9.0  # Achievement (Y)

        # Combine both dimensions for overall mental skills
        overall_score = (norm_i + norm_j) / 2.0

        # Create gradient: Red (0) -> Yellow (0.5) -> Green (1)
        if overall_score <= 0.5:
            # Red to Yellow
            r = 1.0
            g = 2 * overall_score
            b = 0.0
        else:
            # Yellow to Green
            r = 2 * (1 - overall_score)
            g = 1.0
            b = 0.0

        colors[i, j] = [r, g, b]

# Plot the colored grid
for i in range(10):
    for j in range(10):
        rect = Rectangle((x[i] - 0.5, y[j] - 0.5), 1, 1,
                         facecolor=colors[i, j],
                         edgecolor='white', linewidth=1.5, alpha=0.8)
        ax.add_patch(rect)

# Add vertical and horizontal lines to show quadrants more clearly
ax.axvline(x=5.5, color='black', linewidth=2, linestyle='--', alpha=0.7)
ax.axhline(y=5.5, color='black', linewidth=2, linestyle='--', alpha=0.7)

# Subject's score (from the example)
subject_cr = 8.1  # Confidence & Resilience
subject_ac = 8.6  # Achievement & Competitiveness

# Plot subject's position
ax.plot(subject_cr, subject_ac, 'o', markersize=15, color='blue',
        markeredgecolor='black', markeredgewidth=2)

# Add subject label with offset to avoid overlapping with the dot
ax.annotate('Subject', xy=(subject_cr, subject_ac), xytext=(10, 10),
            textcoords='offset points', fontsize=12, fontweight='bold',
            bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.8),
            arrowprops=dict(arrowstyle='->', connectionstyle='arc3,rad=0'))

# Add quadrant annotations OUTSIDE the plot area
# Top-Left: Tense Achiever
ax.text(-3, 8.5, 'TENSE\nACHIEVER', fontsize=14, fontweight='bold',
        ha='left', va='center', color='black',
        bbox=dict(boxstyle='round,pad=0.5', facecolor='yellow', alpha=0.8))

# Top-Right: Confident Achiever
ax.text(13, 8.5, 'CONFIDENT\nACHIEVER', fontsize=14, fontweight='bold',
        ha='right', va='center', color='black',
        bbox=dict(boxstyle='round,pad=0.5', facecolor='lightgreen', alpha=0.8))

# Bottom-Left: Tense Contestant
ax.text(-3, 2.5, 'TENSE\nCONTESTANT', fontsize=14, fontweight='bold',
        ha='left', va='center', color='black',
        bbox=dict(boxstyle='round,pad=0.5', facecolor='lightcoral', alpha=0.8))

# Bottom-Right: Easygoing Contestant
ax.text(13, 2.5, 'EASYGOING\nCONTESTANT', fontsize=14, fontweight='bold',
        ha='right', va='center', color='black',
        bbox=dict(boxstyle='round,pad=0.5', facecolor='yellow', alpha=0.8))

# Set axis labels and title
ax.set_xlabel('Confidence & Resilience (Sten)', fontsize=14, fontweight='bold')
ax.set_ylabel('Achievement & Competitiveness (Sten)', fontsize=14, fontweight='bold')
ax.set_title('SPQ20 Mental Skills Matrix — Confidence vs Achievement',
             fontsize=16, fontweight='bold', pad=20)

# Set axis limits and ticks (extend limits slightly to accommodate outside labels)
ax.set_xlim(0.5, 10.5)
ax.set_ylim(0.5, 10.5)
ax.set_xticks(range(1, 11))
ax.set_yticks(range(1, 11))
ax.set_xticklabels(['1', '2', '3', '4', '5', '6', '7', '8', '9', '10'])
ax.set_yticklabels(['1', '2', '3', '4', '5', '6', '7', '8', '9', '10'])

# Add grid
ax.grid(True, alpha=0.3)

# Make the plot square and tight
ax.set_aspect('equal')
plt.tight_layout()

# Show the plot
plt.show()

