layer = QgsProject.instance().mapLayersByName('tpabelahan')[0]

# Membaca semua titik
remaining = list(layer.getFeatures())

# Mulai dari titik pertama
current = remaining.pop(0)

path = [current]
distances = []

while remaining:

    nearest = None
    min_dist = float('inf')

    for feat in remaining:

        dist = current.geometry().distance(feat.geometry())

        if dist < min_dist:
            min_dist = dist
            nearest = feat

    distances.append((current['Lokasi'], nearest['Lokasi'], min_dist))

    path.append(nearest)
    remaining.remove(nearest)
    current = nearest

# Menampilkan hasil
for a, b, d in distances:
    print(f"{a} - {b} = {d:.2f} m")

# Jarak minimum dan maksimum
min_pair = min(distances, key=lambda x: x[2])
max_pair = max(distances, key=lambda x: x[2])

print("\nJarak terpendek:")
print(f"{min_pair[0]} - {min_pair[1]} = {min_pair[2]:.2f} m")

print("\nJarak terpanjang:")
print(f"{max_pair[0]} - {max_pair[1]} = {max_pair[2]:.2f} m")