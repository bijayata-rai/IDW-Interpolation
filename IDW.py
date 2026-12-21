# Assignment: Inverse Distance Weighting (IDW)

# Input grid with known and unknown values (Taken from the given example on the assignment document)
grid = [
    [1.0, None, 3.0],
    [None, None, 2.0],
    [4.0, 5.0, None]
]

# Defining a function to estimate missing pixel values using Inverse Distance Weighting (IDW)
def idw(grid):

    # Creating a copy of the original grid
    new_grid = []   # Creates an empty list called 'new_grid'
    for row in grid:
        new_grid.append(row.copy())

    # Identifying the unknown pixels
    for i, unknown_row in enumerate(grid):      # Provides both the index and the corresponding value.
        for j, unknown_pixel in enumerate(unknown_row):
            if unknown_pixel is None:       # Checks if the pixel has a missing value.

                # Summations
                sum_weight = 0      # Creates a variable to sum the weights of known pixels.
                sum_weighted_value = 0      # Creates another variable to sum the weighted pixel values.

                # Identifying the known pixels
                for r, row in enumerate(grid):
                    for c, pixel in enumerate(row):
                        if pixel is not None:       

                            # Calculating the Euclidean distance
                            distance_x = j - c
                            distance_y = i - r
                            distance = (distance_x ** 2 + distance_y ** 2) ** 0.5       # Euclidean distance formula

                            # Calculating the weight to implement the inverse distance weighting formula.
                            weight = 1 / distance ** 2

                            # Calculating the weighted value: "The closer the known pixel, the greater its influence on the estimated value."
                            weighted_value = pixel * weight

                            # Calculating the summations
                            sum_weight = sum_weight + weight
                            sum_weighted_value = sum_weighted_value + weighted_value

                # Calculating the interpolated value
                interpolated_value = (sum_weighted_value/sum_weight)        # Implimentation of the final IDW formula

                # Assigning the interpolated value to the new grid
                new_grid[i][j] = interpolated_value

    # Returning the interpolated grid
    return new_grid

# IDW function
result = idw(grid)

# Printing the interpolated grid rounded to one decimal places to match the input grid
for row in result:
    formatted_row = []
    for pixel in row:
        formatted_row.append(float(f"{pixel:.1f}"))     # Converts the string into a float to prevent quotation marks from appearing
    print(formatted_row)