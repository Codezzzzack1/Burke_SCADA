# Oven functions for SCADA system
from .pyqt_classes import DataCollectorThread, MyDict
import datetime as dt

#function to update oven IO indicators
def oven_io_changed(data:dict, **kwargs):
    tag_objects = kwargs['obj']
    line = kwargs['line']

    #update indicators
    for key in tag_objects.keys():
        if len(tag_objects[key]) == 2:
            tag_objects[key][0].status = data[tag_objects[key][1]]
        elif len(tag_objects[key]) == 4:
            tag_objects[key][0].status = [data[tag_objects[key][1]], data[tag_objects[key][2]], data[tag_objects[key][3]]]

#function to display oven data on graphs
def oven_data_display(data:dict, **kwargs):
    # setup variables
    labels = kwargs['labels']
    line = kwargs['line']
    popup = kwargs['popup'] 
    grph = kwargs['grph']
    dir= kwargs['something']
    header = kwargs['header']
    pens = kwargs['pens']
    data = data
    csv_data = MyDict()
    width = 4
    
    # Add data to csv_data
    for csv_key, csv_value in data.items():
        if csv_key in header:
            csv_data.add(csv_key, csv_value)
    
    # Add timestamp
    da_ti = dt.datetime.now()
    time = (da_ti.hour*3600)+(da_ti.minute*60)+da_ti.second
    csv_data.add('seconds', time)

    # Write data to CSV
    popup.csv_writer(f"Oven_Graphs/{line}/{dir}_oven_data_{da_ti.date()}.csv", csv_data, header)

    # Read data from CSV
    row = popup.csv_reader(f"Oven_Graphs/{line}/{dir}_oven_data_{da_ti.date()}.csv")

    # Update labels and plot lines
    for label_key, label_value in labels.items():
        if label_key in data.keys():
            label_value[2].setText(f"{label_value[0]}: {data[label_key]:.2f}")
            # Plot line
            popup.plot_line(grph, label_value[0], row['seconds'].values, row[label_key].values, 
                            pen=popup.graph.mkPen(color=label_value[1], width=width), brush=None)
            width = max(1, width - 1)  # Decrease width for next line

# Function to start data collection threads
def call_threads(fn, **kwargs):
    thread = DataCollectorThread(ip_address=kwargs['ip_address'],
                                tags=kwargs['tags'], instance=kwargs['instance'],
                                seconds=kwargs['seconds'], popup=kwargs['popup'])
    thread.data_collected.connect(lambda: fn(thread.result, **kwargs['fn_kwargs']))
    kwargs['fn_kwargs']['popup'].threads.append(thread)
    print(f"Starting thread: {kwargs['instance']}")
    thread.start()
    return thread

def aerofreeze_display(data:dict, **kwargs):
    # setup variables
    labels = kwargs['labels']
    line = kwargs['line']
    popup = kwargs['popup'] 
    grph = kwargs['grph']
    dir= kwargs['something']
    header = kwargs['header']
    pens = kwargs['pens']
    data = data
    csv_data = MyDict()
    width = 4
    
    # Add data to csv_data
    for csv_key, csv_value in data.items():
        if csv_key in header:
            csv_data.add(csv_key, csv_value)
    
    # Add timestamp
    da_ti = dt.datetime.now()
    time = (da_ti.hour*3600)+(da_ti.minute*60)+da_ti.second
    csv_data.add('seconds', time)

    # Write data to CSV
    popup.csv_writer(f"Oven_Graphs/{line}/{dir}_aerofreeze_data_{da_ti.date()}.csv", csv_data, header)

    # Read data from CSV
    row = popup.csv_reader(f"Oven_Graphs/{line}/{dir}_aerofreeze_data_{da_ti.date()}.csv")

    # Update labels and plot lines
    for label_key, label_value in labels.items():
        if label_key in data.keys():
            label_value[2].setText(f"{label_value[0]}: {data[label_key]:.2f}")
            # Plot line
            popup.plot_line(grph, label_value[0], row['seconds'].values, row[label_key].values, 
                            pen=popup.graph.mkPen(color=label_value[1], width=width), brush=None)
            width = max(1, width - 1)  # Decrease width for next line
