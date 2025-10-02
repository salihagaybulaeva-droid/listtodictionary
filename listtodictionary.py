colors = ["Black", "White", "Red", "Grey"]
codes = ["FF000", "F000F", "FFF00", "F00FF"]

result = []

for i in range (len(colors)):
    result.append({
        "color_name": colors[i],
        "color_code": codes[i],

    })

print(result)