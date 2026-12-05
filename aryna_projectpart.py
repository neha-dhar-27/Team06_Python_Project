import csv

population_growth_data = "C:/Users/aryna/Downloads/population_growth_data.csv"

# Define function for data handling
def filter_pop_data(population_growth_data):
    list_years = []
    list_pop_size = []
    with open(population_growth_data) as csvfile:
        reader = csv.reader(csvfile)
        next(reader)
        for line in reader:
            if line[2] != '' and line[3] != '': # Handles missing values of year or population size
                list_years.append(int(line[2])) # Data is split into 2 lists (x and y)
                list_pop_size.append(float(line[3]))
    return list_years,list_pop_size