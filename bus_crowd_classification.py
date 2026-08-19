buses = {
    "11A": 75,
    "11B": 35,
    "22A": 90,
    "22B": 45
}

for bus, crowd in buses.items():

    if crowd >= 80:
        status = "Very Crowded"
    elif crowd >= 50:
        status = "Moderate"
    else:
        status = "Less Crowded"

    print(bus, ":", crowd, "% →", status)
