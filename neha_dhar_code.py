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
def line_plot(year, pop_size, pred_lin, model_lin, start_year=1950):
    # check that there are no errors in dataset
    if len(year)==0 or len(pop_size)==0:
        print("There are no data to plot")
        return
    if len(year)!=len(pop_size):
        print("Data length does not match")
        return

    #format the linear best-fit line equation
    lin_equ= f"y= {model_lin.coef_[0]:.2f}*(Year-{start_year}) + {model_lin.intercept_:.2f}"

    # set up the visual graph
    plt.figure(figsize=[10,5])
    plt.plot(year,pop_size, marker="o", linestyle="-", label= "Observed Population Size")
    #plot the linear trendline on the graph
    plt.plot(year,pred_lin, linestyle="-", label= f"Linear Model: {lin_equ}")
    plt.title("Population growth in Central and Southern Asia over time")
    plt.xlabel("Year")
    plt.ylabel("Population size")
    plt.legend()
    plt.grid(True)
    plt.show()

#define the polynomial plot
def poly_plot(year, pop_size, pred_poly, model_poly, start_year=1950):
    if len(year)==0 or len(pop_size)==0:
        print("There are no data to plot")
        return
    if len(year)!=len(pop_size):
        print("Data length does not match")
        return

#format the polynomial equation
    #obtain coefficients and intercept from model polynomial fit
    c = model_poly.intercept_
    b = model_poly.coef_[1]
    a = model_poly.coef_[2]
    poly_equ= f"y= {a:.2f}*t^2 + {b:.2f}*t + {c:.2f}  (t=Year-{start_year})"

    # set up visual graph
    plt.figure(figsize=[10,5])
    plt.plot(year, pop_size, marker="o", label= "Observed Population Size")
    #plot the polynomial curve on the graph
    plt.plot(year, pred_poly, linestyle="-", label= f"Polynomial Model: {poly_equ}")
    plt.title("Population growth in Central and Southern Asia over time")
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
line_plot(year, pop_size, pred_lin, model_lin, start_year)
density_plot(pop_size)
poly_plot(year, pop_size, pred_poly, model_poly, start_year)

