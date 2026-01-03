from .scada_sub.pyqt_classes import MainWindow, DataCollectorThread, MyDict, Qt, QWidget, QGridLayout, QVBoxLayout, QPushButton, QLabel
from .scada_sub.var_lists import l4_graphs, l4_indicators, l5_indicators, l5_graphs, l2_indicators, l2_graphs, l4_aero_graphs, l5_aero_graphs
from .scada_sub.scada_functions import oven_io_changed, oven_data_display, call_threads, aerofreeze_display

align_left = Qt.AlignmentFlag.AlignLeft
align_right = Qt.AlignmentFlag.AlignRight
align_top = Qt.AlignmentFlag.AlignTop
align_bottom = Qt.AlignmentFlag.AlignBottom
align_left = Qt.AlignmentFlag.AlignLeft
align_center = Qt.AlignmentFlag.AlignHCenter
align_justify = Qt.AlignmentFlag.AlignJustify

# Main Window
def main_window():
    global window

    window = MainWindow(title="BURKE SCADA Menu", layout="grid", parent=None)
    main_widget = QWidget()
    main_layout = QGridLayout(main_widget)

    # Line 1 Oven SCADA Button
    l1_oven_btn = window.btn("Open L1 Oven SCADA")
    l1_oven_btn.clicked.connect(lambda: menu_btns(fn=None,line='L1', ip_in='10.23.38.41', ip_dis='', ip_stm=''))
    main_layout.addWidget(l1_oven_btn, 0, 0)

    # Line 1 Oven IO SCADA Button
    l1_oven_io_btn = window.btn("Open L1 Oven IO SCADA")
    l1_oven_io_btn.clicked.connect(lambda: menu_btns(fn=None,line='L1', indicators=l4_indicators, ip_in='10.23.38.41', ip_dis='', ip_stm='', menu_btn=l1_oven_io_btn))
    main_layout.addWidget(l1_oven_io_btn, 0, 1)

    # Line 2 Oven SCADA Button
    l2_oven_btn = window.btn("Open L2 Oven SCADA")
    l2_oven_btn.clicked.connect(lambda: menu_btns(fn=oven_graph_window, line='L2', graphs=l2_graphs, menu_btn=l2_oven_btn))
    main_layout.addWidget(l2_oven_btn, 1, 0)

    # Line 2 Oven IO SCADA Button
    l2_oven_io_btn = window.btn("Open L2 Oven IO SCADA")
    l2_oven_io_btn.clicked.connect(lambda: menu_btns(fn=oven_io_window, line='L2', ip_in='10.23.28.133', ip_dis='', ip_stm='', indicators=l2_indicators, menu_btn=l2_oven_io_btn))
    main_layout.addWidget(l2_oven_io_btn, 1, 1)

    # Line 4 Oven SCADA Button
    l4_oven_btn = window.btn("Open L4 Oven SCADA")
    l4_oven_btn.clicked.connect(lambda: menu_btns(fn=oven_graph_window, line='L4', graphs=l4_graphs, menu_btn=l4_oven_btn))
    main_layout.addWidget(l4_oven_btn, 2, 0)

    # Line 4 Oven IO SCADA Button
    l4_oven_io_btn = window.btn("Open L4 Oven IO SCADA")
    l4_oven_io_btn.clicked.connect(lambda: menu_btns(fn=oven_io_window, line='L4', indicators=l4_indicators, ip_in='10.23.38.41', ip_dis='10.23.38.42', ip_stm='10.23.38.78', menu_btn=l4_oven_io_btn))
    main_layout.addWidget(l4_oven_io_btn, 2, 1)

    # Line 5 Oven SCADA Button
    l5_oven_btn = window.btn("Open L5 Oven SCADA") 
    l5_oven_btn.clicked.connect(lambda: menu_btns(fn=oven_graph_window, line='L5', graphs=l5_graphs, menu_btn=l5_oven_btn))
    main_layout.addWidget(l5_oven_btn, 3, 0)

    # Line 5 Oven IO SCADA Button
    l5_oven_io_btn = window.btn("Open L5 Oven IO SCADA") 
    l5_oven_io_btn.clicked.connect(lambda: menu_btns(fn=oven_io_window, line='L5', indicators=l5_indicators, ip_in='10.23.38.21', ip_dis='10.23.38.22', ip_stm='10.23.38.19', menu_btn=l5_oven_io_btn))
    main_layout.addWidget(l5_oven_io_btn, 3, 1)

    # Line 4 Aerofreeze SCADA Button
    l4_aero_btn = window.btn("Open L4 Aerofreeze Temps/CIP SCADA")
    l4_aero_btn.clicked.connect(lambda: menu_btns(fn=aerofreeze_graph_window, line='L4', graphs=l4_aero_graphs, menu_btn=l4_aero_btn))
    main_layout.addWidget(l4_aero_btn, 0, 2)

    # Line 5 Aerofreeze SCADA Button
    l5_aero_btn = window.btn("Open L5 Aerofreeze Temps/CIP SCADA")
    l5_aero_btn.clicked.connect(lambda: menu_btns(fn=aerofreeze_graph_window, line='L5', graphs=l5_aero_graphs, menu_btn=l5_aero_btn))
    main_layout.addWidget(l5_aero_btn, 0, 3)

    window.setCentralWidget(main_widget)

# Menu Button Functions
def menu_btns(fn=None, **kwargs):

    if 'line' in kwargs:
        line = kwargs['line']
        if line == 'L4':
            if fn:
                fn(**kwargs)
        elif line == 'L5':
            if fn:
                fn(**kwargs)
        elif line == 'L2':
            if fn:
                fn(**kwargs)
        elif line == 'L1':
            if fn:
                fn(**kwargs)

# Oven Graph Window
def oven_graph_window( **kwargs):
    # Create Oven SCADA Pop Up Window
    pop_up = MainWindow(title=f"{kwargs['line']} Oven SCADA Graphs", layout="grid", parent=window, menu_btn=kwargs['menu_btn'])
    main_widget = QWidget()
    main_layout = QGridLayout(main_widget)
    line = kwargs['line']
    graphs = kwargs['graphs']
    pens = MyDict()
    col = 0
    row = 0

    # Steam Chamber Graph Pens
    pen1 = pop_up.graph.mkPen(color='#e61919', width=4)
    pen2 = pop_up.graph.mkPen(color='#fdfbf9', width=2)
    pen3 = pop_up.graph.mkPen(color='#4b0082', width=1)
    pen4 = pop_up.graph.mkPen(color='#ffdb58', width=1)
    pen1a = pop_up.graph.mkPen(color='#a9a135', width=4)
    pen3a = pop_up.graph.mkPen(color='#ff7f00', width=1)  
    pen4a = pop_up.graph.mkPen(color='#708090', width=1)
    pens.multi_add([('pen1', pen1), ('pen2', pen2), ('pen3', pen3), ('pen4', pen4),
                    ('pen1a', pen1a), ('pen3a', pen3a), ('pen4a', pen4a)])

    for key in graphs.keys():
        # Iterate through each thread key in the graphs dictionary
        for thread_key in graphs[key].keys():
            # Iterate through each base key and value in the graph dictionary
            print(f"Creating graph for {line} {key} {thread_key}")
            vbox = QVBoxLayout()
            for base_key, base_value in graphs[key][thread_key].items():
                # Create vertical box layout for each graph

                if base_key == 'graph':
                    # Create plot widget
                    grph = pop_up.graph.PlotWidget()
                    grph.setTitle(f"{line} {graphs[key][thread_key]['title']}")
                    grph.setLabel('left', graphs[key][thread_key]['y_axis'])
                    grph.setLabel('bottom', graphs[key][thread_key]['x_axis'])
                    grph.showGrid(x=True, y=True)
                    vbox.addWidget(grph, align_top)
                    graphs[key][thread_key]['graph'] = grph

                if base_key == 'labels':
                    # Create labels for each tag
                    for label_key, label_value in base_value.items():
                        lbl = pop_up.lbl(f"{label_value[0]}: N/A")
                        lbl.setStyleSheet(f"color: {label_value[1]};")
                        vbox.addWidget(lbl, align_left)
                        label_value.append(lbl)

            

            # Create and start data collector thread
            call_threads(fn=oven_data_display, ip_address=graphs[key][thread_key]['ip'], popup=pop_up,
                         tags=graphs[key][thread_key]['tags'], instance=f"{line}_{key}_{thread_key}",
                         seconds=10, fn_kwargs={'labels': graphs[key][thread_key]['labels'], 'line': line, 'popup': pop_up,
                                               'grph': graphs[key][thread_key]['graph'], 'pens': pens, 'something': f'{key}_{thread_key}', 
                                               'header': graphs[key][thread_key]['header']})

                # Add layout to main grid layout
            main_layout.addLayout(vbox, row % 2, col + (row // 2))

            row += 1

    main_layout.setColumnStretch(0, 2)
    pop_up.setCentralWidget(main_widget)

# Oven IO Window
def oven_io_window(**kwargs):

    pop_up = MainWindow(title=f"{kwargs['line']} Oven SCADA IO", layout="grid", parent=window, menu_btn=kwargs['menu_btn'])
    main_widget = QWidget()
    main_layout = QGridLayout(main_widget)  
    tag_objects = MyDict()
    tags = []
    indicators = []
    col = 0
    line = kwargs['line']
    ip_in = kwargs['ip_in']
    ip_dis = kwargs['ip_dis']
    ip_stm = kwargs['ip_stm']
    ind = kwargs['indicators']

    
        #Indicator IO widgets
    for i, indicator in enumerate(ind):
        if not indicator['redundant']:
            indicators.append(pop_up.indicator(ind_dict=indicator, parent=pop_up))
            main_layout.addWidget(indicators[i], i % 10, col + (i // 10))
            tag_objects.multi_add([(f'indicator_{i}', [indicators[i], indicator['tag']])])
            tags.append(indicator['tag'])
        else:
            # Redundant Indicator IO widgets
            indicators.append(pop_up.redundant_indicator(ind_dict=indicator, parent=pop_up))
            main_layout.addWidget(indicators[i], i % 10, col + (i // 10))
            tag_objects.multi_add([(f'indicator_{i}', [indicators[i], indicator['tag'], indicator['tag_a'], indicator['tag_b']])])
            tags.append(indicator['tag']); tags.append(indicator['tag_a']); tags.append(indicator['tag_b'])

    # Infeed Oven Data Collector Thread
    infeed_io_data_collector = DataCollectorThread(ip_address=ip_in, tags=tags, instance=f'{line} Infeed IO Data', seconds=.25, popup=pop_up) 
    infeed_io_data_collector.data_collected.connect(lambda: oven_io_changed(infeed_io_data_collector.result, line=line, popup=pop_up, obj=tag_objects))
    infeed_io_data_collector.start() 
    pop_up.threads.append(infeed_io_data_collector)

    main_layout.setColumnStretch(0, 2)
    pop_up.setCentralWidget(main_widget)

# Define Aerofreeze Graph Window
def aerofreeze_graph_window(**kwargs):
    # Create Oven SCADA Pop Up Window
    pop_up = MainWindow(title=f"{kwargs['line']} Aerofreeze Graphs", layout="grid", parent=window, menu_btn=kwargs['menu_btn'])
    main_widget = QWidget()
    main_layout = QGridLayout(main_widget)
    line = kwargs['line']
    graphs = kwargs['graphs']
    pens = MyDict()
    col = 0
    row = 0

    # Steam Chamber Graph Pens
    pen1 = pop_up.graph.mkPen(color='#e61919', width=4)
    pen2 = pop_up.graph.mkPen(color='#fdfbf9', width=2)
    pen3 = pop_up.graph.mkPen(color='#4b0082', width=1)
    pen4 = pop_up.graph.mkPen(color='#ffdb58', width=1)
    pen1a = pop_up.graph.mkPen(color='#a9a135', width=4)
    pen3a = pop_up.graph.mkPen(color='#ff7f00', width=1)  
    pen4a = pop_up.graph.mkPen(color='#708090', width=1)
    pens.multi_add([('pen1', pen1), ('pen2', pen2), ('pen3', pen3), ('pen4', pen4),
                    ('pen1a', pen1a), ('pen3a', pen3a), ('pen4a', pen4a)])

    for key in graphs.keys():
        # Iterate through each thread key in the graphs dictionary
        for thread_key in graphs[key].keys():
            # Iterate through each base key and value in the graph dictionary
            print(f"Creating graph for {line} {key} {thread_key}")
            vbox = QVBoxLayout()
            for base_key, base_value in graphs[key][thread_key].items():
                # Create vertical box layout for each graph

                if base_key == 'graph':
                    # Create plot widget
                    grph = pop_up.graph.PlotWidget()
                    grph.setTitle(f"{line} {graphs[key][thread_key]['title']}")
                    grph.setLabel('left', graphs[key][thread_key]['y_axis'])
                    grph.setLabel('bottom', graphs[key][thread_key]['x_axis'])
                    grph.showGrid(x=True, y=True)
                    vbox.addWidget(grph, align_top)
                    graphs[key][thread_key]['graph'] = grph

                if base_key == 'labels':
                    # Create labels for each tag
                    for label_key, label_value in base_value.items():
                        lbl = pop_up.lbl(f"{label_value[0]}: N/A")
                        lbl.setStyleSheet(f"color: {label_value[1]};")
                        vbox.addWidget(lbl, align_left)
                        label_value.append(lbl)

            

            # Create and start data collector thread
            call_threads(fn=aerofreeze_display, ip_address=graphs[key][thread_key]['ip'], popup=pop_up,
                         tags=graphs[key][thread_key]['tags'], instance=f"{line}_{key}_{thread_key}",
                         seconds=10, fn_kwargs={'labels': graphs[key][thread_key]['labels'], 'line': line, 'popup': pop_up,
                                               'grph': graphs[key][thread_key]['graph'], 'pens': pens, 'something': f'{key}_{thread_key}', 
                                               'header': graphs[key][thread_key]['header']})

                # Add layout to main grid layout
            main_layout.addLayout(vbox, row % 2, col + (row // 2))

            row += 1

    main_layout.setColumnStretch(0, 2)
    pop_up.setCentralWidget(main_widget)   

# Define Aerofreeze IO Window
def aerofreeze_io_window(**kwargs):
    pass


