# EE-Lab-Data-Automation-and-visualization
A python tool using NumPy and matplotlib to Automatically calculate the resistance values and plot the V-I characteristics graph

## Key Features
- **Automated Math:** Uses `NumPy` for vectorized Ohm's Law calculations (R = V/I).
- **Professional Plotting:** Uses `Matplotlib` to generate high-resolution (300 DPI) V-I characteristic curves.
- **Data Export:** Automatically generates a `data_results.csv` with the processed resistance values.
- **Precision:** Forced X/Y axis ticks to match exact experimental measurements.

## Sample Output
![V-I Graph](lab_results.png)

## Project Structure
- `lab_analyzer.py`: Main Python script.
- `data.csv`: Raw input data (Voltage, Current).
- `data_results.csv`: Generated output file with calculated resistance values.
