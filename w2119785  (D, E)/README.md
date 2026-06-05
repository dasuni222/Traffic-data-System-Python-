# Traffic Volume Histogram Visualizer

## Overview

This project is a Python-based Traffic Volume Histogram Visualizer developed using Tkinter and CSV data processing. The application reads traffic data from CSV files, analyzes vehicle counts at different junctions, and displays the results as a graphical histogram.

The program allows users to enter a specific date, load the corresponding traffic dataset, process the traffic volume information, and visualize vehicle counts for each junction across different hours of the day.

## Features

* Date validation with user-friendly input handling.
* Automatic loading of traffic data files based on the selected date.
* CSV file processing using Python's built-in CSV module.
* Vehicle count aggregation by hour and junction.
* Interactive histogram visualization using Tkinter Canvas.
* Color-coded bars for different traffic junctions.
* Display of traffic volume values above each histogram bar.
* Legend for identifying junctions.
* Option to load and analyze multiple datasets without restarting the application.
* Error handling for missing files and invalid CSV structures.

## Technologies Used

* Python 3
* Tkinter (GUI Development)
* CSV Module
* Collections (defaultdict)

## Project Structure

* `get_valied_date_input()` – Validates and obtains user date input.
* `process_file()` – Reads and processes traffic data from CSV files.
* `HistogramApp` – Creates and displays the traffic volume histogram.
* `draw_histogram()` – Draws axes, legends, labels, and histogram bars.
* `main()` – Controls program execution and user interaction.

## Input Data Format

The CSV file should contain at least the following columns:

| Column Name  | Description                    |
| ------------ | ------------------------------ |
| timeOfDay    | Time when traffic was recorded |
| JunctionName | Name of the traffic junction   |

Example:

```csv
timeOfDay,JunctionName
08:15,Elm Avenue
08:30,Hanley Highway
09:00,Elm Avenue
```

## How the Program Works

1. The user enters a valid day, month, and year.
2. The system locates the corresponding traffic data CSV file.
3. Traffic records are grouped according to:

   * Hour of the day
   * Junction name
4. Vehicle counts are calculated for each junction.
5. A histogram is generated displaying traffic volumes.
6. Users can choose to load another dataset or exit the application.

## Error Handling

The application handles:

* Invalid date inputs
* Non-numeric user inputs
* Missing CSV files
* Missing required CSV columns

## Learning Outcomes

This project demonstrates:

* File handling in Python
* Data aggregation and analysis
* GUI development using Tkinter
* Data visualization techniques
* Error handling and validation
* Object-Oriented Programming concepts

## Author

Dasuni Navodya Rajapakshe

## License

This project was developed for academic and educational purposes.
