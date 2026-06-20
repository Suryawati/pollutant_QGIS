layer1 = QgsProject.instance().mapLayersByName('tpabelahan')[0]
layer2 = QgsProject.instance().mapLayersByName('lokasitpabelahantengah')[0]

features2 = list(layer2.getFeatures())

for feat1 in layer1.getFeatures():

    min_distance = float('inf')
    nearest_name = None

    for feat2 in features2:

        distance = feat1.geometry().distance(feat2.geometry())

        if distance < min_distance:
            min_distance = distance
            nearest_name = feat2['Lokasi']

    print(
        f"{feat1['Lokasi']} → {nearest_name} = {min_distance:.2f} m"
    )