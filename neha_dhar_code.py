import matplotlib.pyplot as plt
import seaborn as sns

# define the scatter plot of the data
def scatter_plot(year, pop_size):
    # check that there are no errors in dataset
    if len(year)==0 or len(pop_size)==0:
        print("There are no data to plot")
        return
    if len(year)!=len(pop_size):
        print("Data length does not match")
        return

    # set up the visual graph
    plt.figure(figsize=[10,5])
    plt.plot(year,pop_size, "o", label= "Observed Population Size")
    plt.title("Population growth in Central and Southern Asia over time")
    plt.xlabel("Year")
    plt.ylabel("Population size")
    plt.legend()
    plt.grid(True)
    plt.show()

#define the line plot of the data
def line_plot(year, pop_size):
    # check that there are no errors in dataset
    if len(year)==0 or len(pop_size)==0:
        print("There are no data to plot")
        return
    if len(year)!=len(pop_size):
        print("Data length does not match")
        return

    # set up the visual graph
    plt.figure(figsize=[10,5])
    plt.plot(year,pop_size, marker="o", label= "Observed Population Size")
    plt.title("Population growth in Asia over time")
    plt.xlabel("Year")
    plt.ylabel("Population size")
    plt.legend()
    plt.grid(True)
    plt.show()

#define the density plot
def density_plot(pop_size):
    # check that there are no errors in dataset
    if len(pop_size)==0:
        print("There are no data to plot")
        return

    # set up the visual graph
    plt.figure(figsize=[10,5])
    sns.kdeplot(pop_size)
    plt.title("Distribution of Population over time")
    plt.xlabel("Population size")
    plt.ylabel("Density")
    plt.grid(True)
    plt.show()

# call the graphing functions
scatter_plot(year, pop_size)
line_plot(year, pop_size)
density_plot(pop_size)

