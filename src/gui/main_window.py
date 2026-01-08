import tkinter as tk
from typing import Optional, Dict, Any
from gui.input_panel import InputPanel
from gui.canvas_manager import CanvasManager
from simulation.parallax_engine import ParallaxEngine


class MainWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Stellar parallax simulator")
        self.geometry("1600x800")
        self.simulation_engine = ParallaxEngine()
        self.setup_ui()
        self.setup_event_bindings()
        self.set_theme()
    
    def setup_ui(self):
        self.main_frame = tk.Frame(self, bg='#1a1a2e')
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
        self.input_panel = InputPanel(self.main_frame, self)
        self.input_panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10), pady=10)
        
        self.canvas_frame = tk.Frame(self.main_frame, bg='#1a1a2e')
        self.canvas_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        self.info_panel = self.create_info_panel()
        self.info_panel.pack(side=tk.TOP, fill=tk.X, pady=(0, 10))
        
        self.canvas_manager = CanvasManager(self.canvas_frame)
        self.canvas_manager.pack(fill=tk.BOTH, expand=True)
        
        self.status_bar = self.create_status_bar()
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X, pady=(10, 0))
    
    def create_info_panel(self) -> tk.Frame:
        frame = tk.Frame(self.canvas_frame, bg='#16213e', relief=tk.RAISED, borderwidth=1)
        
        tk.Label(frame, text="Active simulation: ", bg='#16213e', fg='#e6e6e6', 
                font=('Arial', 10, 'bold')).pack(side=tk.LEFT, padx=5)
        
        self.simulation_status = tk.Label(frame, text="None", bg='#16213e', 
                                         fg='#ff6b6b', font=('Arial', 10, 'bold'))
        self.simulation_status.pack(side=tk.LEFT, padx=5)
        
        tk.Frame(frame, width=2, bg='#0f3460').pack(side=tk.LEFT, padx=10, fill=tk.Y)
        
        tk.Label(frame, text="Time: ", bg='#16213e', fg='#e6e6e6',
                font=('Arial', 10)).pack(side=tk.LEFT, padx=5)
        
        self.time_label = tk.Label(frame, text="0.0 years", bg='#16213e', 
                                  fg='#4ecdc4', font=('Arial', 10, 'bold'))
        self.time_label.pack(side=tk.LEFT, padx=5)
        
        return frame
    
    def create_status_bar(self) -> tk.Frame:
        frame = tk.Frame(self.canvas_frame, bg='#0f3460', height=25)
        
        self.status_message = tk.Label(frame, text="Ready to simulate", 
                                      bg='#0f3460', fg='#e6e6e6', anchor=tk.W)
        self.status_message.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=10)
        
        tk.Label(frame, text="v1.0.0", bg='#0f3460', fg='#a9a9a9',
                font=('Arial', 8)).pack(side=tk.RIGHT, padx=10)
        
        return frame
    
    def setup_event_bindings(self):
        self.input_panel.set_callbacks(
            on_start=self.on_simulation_start,
            on_stop=self.on_simulation_stop,
            on_clear=self.on_simulation_clear,
            on_parameters_change=self.on_parameters_change
        )
        
        self.after(100, self.update_display)
    
    def on_simulation_start(self, parameters: Dict[str, Any]):
        try:
            if 'num_stars' in parameters:
                try:
                    num_stars = int(parameters['num_stars'])
                    if num_stars > 0:
                        self.canvas_manager.update_fixed_stars_count(num_stars)
                except:
                    pass
            
            self.simulation_engine.configure(parameters)
            self.simulation_engine.start()
            
            self.simulation_status.config(text="In execution", fg='#4ecdc4')
            self.status_message.config(text="Simulation started")
            
            self.canvas_manager.set_simulation_engine(self.simulation_engine)
            self.canvas_manager.start_animation()
            
        except ValueError as e:
            self.status_message.config(text=f"Error: {str(e)}", fg='#ff6b6b')
    
    def on_simulation_stop(self):
        self.simulation_engine.stop()
        self.simulation_status.config(text="Paused", fg='#ffa500')
        self.status_message.config(text="Simulation paused")
        self.canvas_manager.stop_animation()
    
    def on_simulation_clear(self):
        self.simulation_engine.clear()
        self.simulation_status.config(text="None", fg='#ff6b6b')
        self.time_label.config(text="0.0 years")
        self.status_message.config(text="Cleaned simulation")
        self.canvas_manager.clear()
    
    def on_parameters_change(self, parameters: Dict[str, Any]):
        if 'num_stars' in parameters:
            try:
                num_stars = int(parameters['num_stars'])
                if num_stars > 0:
                    self.canvas_manager.update_fixed_stars_count(num_stars)
            except:
                pass
        
        if 'distance' in parameters:
            try:
                dist = float(parameters['distance'])
                if dist > 0:
                    self.status_message.config(text=f"Distance: {dist} parsecs")
            except:
                pass
    
    def update_display(self):
        if self.simulation_engine and self.simulation_engine.is_running:
            self.simulation_engine.update()
        
            current_time = self.simulation_engine.time
            self.time_label.config(text=f"{current_time:.2f} years")
        
            self.canvas_manager.update_frame()
    
        self.after(50, self.update_display)
    
    def set_theme(self):
        self.configure(bg='#1a1a2e')
        
        default_font = ('Arial', 10)
        self.option_add('*Font', default_font)
        
        widget_bg = '#16213e'
        widget_fg = '#e6e6e6'
        
        self.option_add('*Label*Background', widget_bg)
        self.option_add('*Label*Foreground', widget_fg)
        self.option_add('*Frame*Background', widget_bg)
        self.option_add('*Button*Background', '#0f3460')
        self.option_add('*Button*Foreground', widget_fg)
        self.option_add('*Entry*Background', '#2d4059')
        self.option_add('*Entry*Foreground', widget_fg)
        self.option_add('*Entry*insertBackground', widget_fg)
        self.option_add('*Checkbutton*Background', widget_bg)
        self.option_add('*Checkbutton*Foreground', widget_fg)
        self.option_add('*Scale*Background', widget_bg)
        self.option_add('*Scale*Foreground', widget_fg)
        self.option_add('*Scale*TroughColor', '#0f3460')
    
    def on_closing(self):
        self.simulation_engine.stop()
        self.canvas_manager.stop_animation()
        self.destroy()