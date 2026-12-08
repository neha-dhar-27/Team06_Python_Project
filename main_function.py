def main():
  # Preprocess the data and split into 2 variable lists
  try:
    year, pop_size = filter_pop_data(population_growth_data)
  except FileNotFoundError:
    print("File directory not found.")
  # Compute the population growth rate
  rates = calculate_growth_rate(pop_size)
  # Convert population size and years to x and y
  x, y = new_start(year, pop_size)
  # Run a linear regression on the variables
  lin_model, lin_predictions = linear_regression(x,y)
  # Run a polynomial regression on the variables
  poly_model, poly_predictions = poly_regression(x,y)
  # Compute the R squared to evaluate the model
  r2_linear = evaluation_linear_model(y,lin_predictions)
  r2_poly = evaluation_poly_model(y,poly_predictions)
  # Display the linear equation and its interpretations
  interpret_linear_regression(lin_model, r2_linear)
  # Display the polynomial equation and its interpretations
  interpret_poly_regression(poly_model, r2_poly)
  # Compare both R^2 and determine which model is a better fit
  model_comparison(r2_linear, r2_poly)
  # Describe trends observed in the graphs
  trends_description(year, pop_size, rates)
  # Save all generated results into a new .csv file
  saving_of_results(year, pop_size, rates, lin_predictions, poly_predictions, r2_linear,r2_poly)
  # Generate 4 graphs using the produced data
  scatter_plot(year, pop_size)
  line_plot(year, pop_size, lin_predictions, lin_model, start_year=1950)
  poly_plot(year, pop_size, poly_predictions, poly_model, start_year=1950)
  density_plot(pop_size)

main()