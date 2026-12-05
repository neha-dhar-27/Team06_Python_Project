
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.metrics import r2_score

polynomial_degree=2
start_year=1950
def calculate_growth_rate(pop_size):
    #Gives the yearly growth rate in %, the very first year does not have a rate
    rates=[None]
    for i in range(1, len(pop_size)):
        rate=(pop_size[i]-pop_size[i-1])/pop_size[i-1]*100
        rates.append(rate)
    return rates
def new_start(year, pop_size):
    #Turn the years and population size into x and y
    x=(np.array(year)-start_year).reshape(-1,1)
    y=np.array(pop_size)
    return x,y
def linear_regression(x,y):
    #Creates a linear regression and gives the model and prediction
    model=LinearRegression()
    model.fit(x,y)
    predictions=model.predict(x)
    return model, predictions
def poly_regression(x,y):
    #Creates a polynomial regression and gives the model and prediction
    poly=PolynomialFeatures(degree=polynomial_degree)
    x_poly=poly.fit_transform(x)
    model=LinearRegression()
    model.fit(x_poly,y)
    predictions=model.predict(x_poly)
    return model, predictions
def evaluation_model(y,predictions):
    #Gives the R^2 value
    r2=r2_score(y, predictions)
    return r2
def interpret_linear_regression(model, r2):
    #Prints the linear regression and its meaning
    print("Linear Regression")
    print(f"The equation of this regression is:{model.intercept_:.2f}+")
    print(f"{model.coef_[0]:.2f}*(YEAR-{start_year})[thousands]")
    print(f"R^2={r2:.4f}")
    print(f"The average population grew by {model.coef_[0]:.2f} thousands of people per year")

def interpret_poly_regression(model, r2):
    #Print the linear equation of the polynomial regression and its meaning
    b1=model.coef_[1]
    b2=model.coef_[2]
    print(f"Polynomial Regression of degree {polynomial_degree}")
    print(f"The equation to represent the population is:{model.intercept_:.2f} + {b1:.2f}*t+")
    print(f"{b2:.2f}*t^2, where t=YEAR-{start_year}")
    print(f"R^2={r2:.4f}")
    if b2>0:
        print("Since t^2 is positive it will make the curve bend upwards, so the number of people added each year will grow over the period.")
    else:
        print("Since t^2 is negative it will make the curve bend downwards, so the number of people added each year will decrease over the period")
def model_comparison(r2_lin, r2_poly):
    #determines the best statistical study method by comparing R^2
    print("Comparison")
    print(f"Linear R^2={r2_lin:.4f}")
    print(f"Polynomial R^2={r2_poly:.4f}")
    if r2_poly>r2_lin:
        print("Polynomial model fits better because linear isn't able to follow the curve created by the population data")
    else:
        print("The linear model works as much as the polynomial so it is possible to use the linear model")
def trends_description(year, pop_size, rates):
    #describes the trend of the graph
    print("Trends")
    print(f"Population increased from {pop_size[0]:.0f} thousands starting from year{year[0]} to {pop_size[-1]:.0f} thousands({year[-1]}) by about {pop_size[-1]/pop_size[0]:.1f} times greater")
    acceptable_rates= rates[1:]
    peak=max(acceptable_rates)
    peak_year=year[acceptable_rates.index(peak)+1]
    print(f"The population yearly growth peaked at {peak:.2f}% in {peak_year} and dropped to {acceptable_rates[-1]:.2f} % in {year[-1]}, which means the population is still growing but slowly")
def saving_of_results(filename, year, pop_size, rates, pred_lin, pred_poly, r2_lin,r2_poly):
    #write the results like growth and model predictions into a CSV file
    with open(filename, 'w') as file:
        file.write("Year,Population (thousands),Growth Rate (%),Linear Prediction,Polynomial Prediction\n")
        for i in range(len(year)):
            if rates[i] is None:
                text_rate=""
            else:
                text_rate=f"{rates[i]:.4f}"
            file.write(f"{year[i]},{pop_size[i]:.3f},{text_rate},{pred_lin[i]:.3f},{pred_poly[i]:.3f}\n")

        file.write("\nModel, R squared\n")
        file.write(f"Linear,{r2_lin:.4f}\n")
        file.write(f"Polynomial,{r2_poly:.4f}\n")
    print(f"Results saved to {filename}")
def modelling_processing(year, pop_size):
    #This is to run the program in order
    rates=calculate_growth_rate(pop_size)
    x,y=new_start(year,pop_size)
    model_lin, pred_lin=linear_regression(x,y)
    model_poly, pred_poly=poly_regression(x,y)
    r2_lin= evaluation_model(y, pred_lin)
    r2_poly=evaluation_model(y, pred_poly)
    interpret_linear_regression(model_lin, r2_lin)
    interpret_poly_regression(model_poly, r2_poly)
    model_comparison(r2_lin, r2_poly)
    trends_description(year, pop_size, rates)
    saving_of_results("population_results.csv", year, pop_size, rates, pred_lin, pred_poly, r2_lin, r2_poly)


