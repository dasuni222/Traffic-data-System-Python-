from tkinter import Tk, Canvas, filedialog
import csv
from collections import defaultdict


def get_valied_date_input():
 
#Enter the valied date
    day, month, year = 0, 0, 0
    while not (1 <= day <= 31) or not (1 <= month <= 12) or not (2000 <= year <= 2024):
        try:
            day = int(input("Enter the day (DD): "))
            month = int(input("Enter the month (MM): "))
            year = int(input("Enter the year (YYYY): "))
            if not (1 <= day <= 31):
                print("Day must be between 1 and 31!")
            if not (1 <= month <= 12):
                print("Month must be between 1 and 12!")
            if not (2000 <= year <= 2024):
                print("Year must be between 2000 and 2024!")
        except ValueError:
            print("Invalid input! Please enter integers.")
    return day, month, year


def process_file(file_path):

#Compute outcomes
    outcomes = defaultdict(lambda: defaultdict(int))
    try:
        with open(file_path, mode='r') as csv_file:
            reader = csv.DictReader(csv_file)
            for row in reader:
                hour = int(row['timeOfDay'].split(':')[0])
                junction = row['JunctionName']
                outcomes[hour][junction] += 1
        return outcomes
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
        return None
    except KeyError as e:
        print(f"Error: Missing column {e} in the CSV file.")
        return None
    

# HistogramApp class
class HistogramApp:
    def __init__(self, master, traffic_data, selected_date):



        self.master = master
        self.traffic_data = traffic_data
        self.selected_date = selected_date

#Configure master window         
        master.title("Traffic Volume Histogram")
        self.canvas_width = 1200
        self.canvas_height = 700
        self.canvas = Canvas(master, width=self.canvas_width, height=self.canvas_height, bg="white")
        self.canvas.pack()

#Draw the histogram        
        self.draw_histogram()

    def draw_histogram(self):
        
        
    
#Title        
        self.canvas.create_text(
            self.canvas_width / 2, 20,
            text=f"Traffic Volume on {self.selected_date}",
            font=("Arial", 16, "bold"),
            fill="black"
        )
        

#Determine scaling factors        
        max_value = max(
            max(junction_data.values()) for junction_data in self.traffic_data.values()
        )
        bar_width = 13  
        spacing = 15  
        scaling_factor = (self.canvas_height - 150) / max_value
        

#Define axis boundaries        
        margin = 100
        x_start = margin
        y_start = self.canvas_height - margin
        x_end = self.canvas_width - margin
        y_end = margin

#Draw axes    
        self.canvas.create_line(x_start, y_start, x_start, y_end, width=2)  
        self.canvas.create_line(x_start, y_start, x_end, y_start, width=2)  

#Add axis labels         
        self.canvas.create_text(x_start - 30, y_end, text="The number of vehicles", angle=90, font=("Arial", 12))
        self.canvas.create_text(x_end, y_start + 30, text="Hours", font=("Arial", 12))

#Colour legend and labels        
        colors = ["red", "blue", "green", "orange", "purple"]
        junctions = list(next(iter(self.traffic_data.values())).keys())
        for i, junction in enumerate(junctions):
            self.canvas.create_rectangle(
                x_end - 200, y_end + (i * 20) + 20,
                x_end - 180, y_end + (i * 20) + 40,
                fill=colors[i]
            )
            self.canvas.create_text(
                x_end - 160, y_end + (i * 20) + 30,
                text=junction, anchor="w", font=("Arial", 10)
            )

#Draw bars        
        for hour, junction_data in self.traffic_data.items():
            x_position = x_start + (int(hour) * (bar_width * len(junctions) + spacing))
            for i, (junction, volume) in enumerate(junction_data.items()):
                bar_height = volume * scaling_factor
                self.canvas.create_rectangle(
                    x_position + (i * bar_width),
                    y_start - bar_height,
                    x_position + ((i + 1) * bar_width),
                    y_start,
                    fill=colors[i],
                    outline="black"
                )
                
                self.canvas.create_text(
                    x_position + (i * bar_width) + bar_width / 2,
                    y_start - bar_height - 10,  
                    text=str(volume), font=("Arial", 8), fill="black"
                )
                
#Add hour labels            
            self.canvas.create_text(
                x_position + ((bar_width * len(junctions)) / 2),
                y_start + 20, text=hour, font=("Arial", 10)
            )

def main():

#Directory for traffic data files
    DIRECTORY = "C:/iit"

    while True:
        day, month, year = get_valied_date_input()
        file_path = f"{DIRECTORY}/traffic_data{day:02d}{month:02d}{year}.csv"

        outcomes = process_file(file_path)
        if outcomes:
            selected_date = f"{day:02d}/{month:02d}/{year}"
            root = Tk()
            app = HistogramApp(root, outcomes, selected_date)
            root.mainloop()

# Validate input for "Y" or "N"
        while True:
            retry = input("Do you want to load again? (Y/N) Y for yes N for no: ").strip().upper()
            if retry in ("Y", "N"):
                break
            else:
                print("Invalid input! Please enter 'Y' or 'N' ")
        
        if retry == "N":
            print("***Thank you!! Come Again...***")
            break


main()


