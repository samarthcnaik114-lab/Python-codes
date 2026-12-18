import matplotlib.pyplot as plt

height = [150, 155, 160, 162, 165, 170, 175, 180]
weight = [45, 48, 50, 52, 55, 60, 65, 70]

plt.scatter(height, weight, color='red', marker='o', s=50)

plt.title('Height vs Weight of Students')
plt.xlabel('Height (cm)')
plt.ylabel('Weight (kg)')

plt.grid(True)
plt.show()