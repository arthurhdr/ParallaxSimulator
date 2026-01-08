import tkinter as tk
from tkinter import ttk
from typing import Dict, Any, Optional, Callable


class InputPanel(tk.Frame):
    DEFAULT_VALUES = {
        'distance': '1.0',
        'vx': '0.0',
        'vy': '0.0',
        'resolution': '0.1',
        'inclination': '0.0',
        'time_step': '0.1',
        'trail_enabled': False,
        'show_labels': False,
        'animation_speed': 50,
        'num_stars': 100
    }
    
    def __init__(self, parent, main_window):
        super().__init__(parent, bg='#16213e')
        self.main_window = main_window
        
        self.start_callback: Optional[Callable] = None
        self.stop_callback: Optional[Callable] = None
        self.clear_callback: Optional[Callable] = None
        self.parameters_change_callback: Optional[Callable] = None
        
        self.vars = self.create_variables()
        
        self.tooltips = {}
        
        self.setup_ui()
    
    def create_variables(self) -> Dict[str, tk.Variable]:
        return {
            'distance': tk.StringVar(value=self.DEFAULT_VALUES['distance']),
            'vx': tk.StringVar(value=self.DEFAULT_VALUES['vx']),
            'vy': tk.StringVar(value=self.DEFAULT_VALUES['vy']),
            'resolution': tk.StringVar(value=self.DEFAULT_VALUES['resolution']),
            'inclination': tk.StringVar(value=self.DEFAULT_VALUES['inclination']),
            'time_step': tk.StringVar(value=self.DEFAULT_VALUES['time_step']),
            'num_stars': tk.StringVar(value=str(self.DEFAULT_VALUES['num_stars'])),
            'trail_enabled': tk.BooleanVar(value=self.DEFAULT_VALUES['trail_enabled']),
            'show_labels': tk.BooleanVar(value=self.DEFAULT_VALUES['show_labels']),
            'animation_speed': tk.IntVar(value=self.DEFAULT_VALUES['animation_speed'])
        }
    
    def setup_ui(self):
        title_frame = tk.Frame(self, bg='#16213e')
        title_frame.pack(fill=tk.X, pady=(0, 15))
        
        tk.Label(title_frame, text="Simulation control", 
                bg='#16213e', fg='#4ecdc4', 
                font=('Arial', 12, 'bold')).pack()
        
        ttk.Separator(self, orient='horizontal').pack(fill=tk.X, pady=5)
        
        self.canvas = tk.Canvas(self, bg='#16213e', highlightthickness=0)
        scrollbar = tk.Scrollbar(self, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = tk.Frame(self.canvas, bg='#16213e')
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )
        
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=scrollbar.set)
        
        self.canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        self.create_parameter_section()
        
        self.create_control_buttons()
        
        self.create_display_section()
    
    def create_parameter_section(self):
        param_frame = tk.LabelFrame(self.scrollable_frame, text="Simulation parameters",
                                   bg='#16213e', fg='#e6e6e6', font=('Arial', 10, 'bold'),
                                   padx=10, pady=10)
        param_frame.pack(fill=tk.X, padx=5, pady=5)
        
        self.create_input_field(param_frame, "Distance (parsecs):", 
                               "distance", 0, "Distance to the target star in parsecs")
        
        self.create_input_field(param_frame, "Proper velocity X (px/year):", 
                               "vx", 1, "Proper velocity on the x axis")
        
        self.create_input_field(param_frame, "Proper velocity Y (px/year):", 
                               "vy", 2, "Proper velocity on the y axis")
        
        self.create_input_field(param_frame, "Resolution (arcsec/pixel):", 
                               "resolution", 3, "Telescope resolution")
        
        self.create_input_field(param_frame, "Inclination (degrees):", 
                               "inclination", 4, "Orbit inclination angle")
        
        self.create_input_field(param_frame, "Time between captures (years):", 
                               "time_step", 5, "time interval between frames")
        
        self.create_input_field(param_frame, "Background stars:", 
                               "num_stars", 6, "Number of background stars")
        
        self.conversion_label = tk.Label(param_frame, bg='#16213e', fg='#a9a9a9',
                                        font=('Arial', 9))
        self.conversion_label.grid(row=7, column=0, columnspan=2, pady=5, sticky='w')
        self.update_conversion_label()
    
    def create_input_field(self, parent, label_text, var_name, row, tooltip_text):
        label = tk.Label(parent, text=label_text, bg='#16213e', fg='#e6e6e6',
                        anchor='w')
        label.grid(row=row, column=0, sticky='w', padx=(0, 10), pady=3)
        
        entry = tk.Entry(parent, textvariable=self.vars[var_name],
                        bg='#2d4059', fg='#e6e6e6', insertbackground='white',
                        width=15, relief=tk.FLAT)
        entry.grid(row=row, column=1, sticky='ew', pady=3)
        
        if var_name in ['distance', 'resolution', 'time_step']:
            entry.config(validate='key', 
                        validatecommand=(self.register(self.validate_positive), '%P'))
    
    def create_control_buttons(self):
        button_frame = tk.Frame(self.scrollable_frame, bg='#16213e')
        button_frame.pack(fill=tk.X, padx=5, pady=10)
        
        self.start_btn = tk.Button(button_frame, text="▶ Start", 
                                  command=self.on_start,
                                  bg='#4ecdc4', fg='#1a1a2e',
                                  font=('Arial', 10, 'bold'),
                                  padx=20, pady=5, relief=tk.RAISED)
        self.start_btn.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        
        self.stop_btn = tk.Button(button_frame, text="⏸ Stop", 
                                 command=self.on_stop,
                                 bg='#ffa500', fg='#1a1a2e',
                                 font=('Arial', 10, 'bold'),
                                 padx=20, pady=5, relief=tk.RAISED)
        self.stop_btn.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        
        self.clear_btn = tk.Button(button_frame, text="🗑 Clear", 
                                  command=self.on_clear,
                                  bg='#ff6b6b', fg='#1a1a2e',
                                  font=('Arial', 10, 'bold'),
                                  padx=20, pady=5, relief=tk.RAISED)
        self.clear_btn.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
    
    def create_display_section(self):
        display_frame = tk.LabelFrame(self.scrollable_frame, text="Exhibition",
                                     bg='#16213e', fg='#e6e6e6', font=('Arial', 10, 'bold'),
                                     padx=10, pady=10)
        display_frame.pack(fill=tk.X, padx=5, pady=5)
        
        row = 0
        
        trail_cb = tk.Checkbutton(display_frame, text="Show trail", 
                                 variable=self.vars['trail_enabled'],
                                 bg='#16213e', fg='#e6e6e6',
                                 selectcolor='#0f3460',
                                 command=self.on_parameters_change)
        trail_cb.grid(row=row, column=0, sticky='w', pady=3)
        row += 1
        
        labels_cb = tk.Checkbutton(display_frame, text="Show magnitude", 
                                  variable=self.vars['show_labels'],
                                  bg='#16213e', fg='#e6e6e6',
                                  selectcolor='#0f3460',
                                  command=self.on_parameters_change)
        labels_cb.grid(row=row, column=0, sticky='w', pady=3)
        row += 1
        
        display_frame.columnconfigure(1, weight=1)
    
    def validate_positive(self, value):
        if value == "":
            return True
        try:
            num = float(value)
            return num > 0
        except:
            return False
    
    def update_conversion_label(self):
        try:
            resolution = float(self.vars['resolution'].get())
            distance = float(self.vars['distance'].get())
            AU_per_pixel = resolution * distance
            self.conversion_label.config(
                text=f"1 pixel = {AU_per_pixel:.3f} AU"
            )
        except:
            self.conversion_label.config(text="1 pixel = ... AU")
    
    def on_start(self):
        if self.start_callback:
            try:
                params = self.get_parameters()
                self.start_callback(params)
            except ValueError as e:
                self.main_window.status_message.config(
                    text=f"Error on parameters: {str(e)}", 
                    fg='#ff6b6b'
                )
    
    def on_stop(self):
        if self.stop_callback:
            self.stop_callback()
    
    def on_clear(self):
        if self.clear_callback:
            self.clear_callback()
    
    def on_parameters_change(self, *args):
        self.update_conversion_label()
        if self.parameters_change_callback:
            params = self.get_parameters()
            self.parameters_change_callback(params)
    
    def on_speed_change(self, value):
        self.on_parameters_change()
    
    def get_parameters(self) -> Dict[str, Any]:
        params = {}
        for key, var in self.vars.items():
            if isinstance(var, (tk.StringVar, tk.IntVar)):
                value = var.get()
                if key in ['distance', 'vx', 'vy', 'resolution', 'inclination', 'time_step']:
                    try:
                        params[key] = float(value)
                    except:
                        params[key] = 0.0
                elif key == 'num_stars':
                    params[key] = int(value)
                else:
                    params[key] = value
            elif isinstance(var, tk.BooleanVar):
                params[key] = var.get()
        
        return params
    
    def set_callbacks(self, on_start=None, on_stop=None, 
                     on_clear=None, on_parameters_change=None):
        self.start_callback = on_start
        self.stop_callback = on_stop
        self.clear_callback = on_clear
        self.parameters_change_callback = on_parameters_change