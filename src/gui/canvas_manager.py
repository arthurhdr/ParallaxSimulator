import tkinter as tk
import random
from typing import List, Dict, Any, Optional, Tuple
from simulation.parallax_engine import ParallaxEngine
from models.star import Star
from models.spectral_class import SpectralClass, SpectralClassFactory


class CanvasManager(tk.Canvas):
    def __init__(self, parent):
        self.width = 1600
        self.height = 600
        
        super().__init__(parent, 
                         width=self.width, 
                         height=self.height, 
                         bg='black',
                         highlightthickness=0)
        
        self.simulation_engine: Optional[ParallaxEngine] = None
        
        self.animation_running = False
        self.animation_id = None
        
        self.fixed_stars: List[int] = []
        self.target_star_id: Optional[int] = None
        self.target_text_id: Optional[int] = None
        self.trail_elements: List[int] = []
        
        self.show_labels = False
        self.show_trail = False
        self.trail_positions: List[Tuple[float, float]] = []
        self.max_trail_length = 500
        
        self.current_fixed_stars_count = 25
    
        self.setup_canvas()
    
    def setup_canvas(self):
        self.draw_reference_grid()
        self.draw_fixed_stars(self.current_fixed_stars_count)
        self.draw_coordinate_axes()
    
    def draw_reference_grid(self):
        grid_color = '#222244'
        
        center_x = self.width // 2
        center_y = self.height // 2
        
        for x in range(-self.width//2, self.width//2 + 1, 50):
            canvas_x = x + center_x
            self.create_line(canvas_x, 0, canvas_x, self.height, 
                            fill=grid_color, width=1, tags='grid')
        
        for y in range(-self.height//2, self.height//2 + 1, 50):
            canvas_y = y + center_y
            self.create_line(0, canvas_y, self.width, canvas_y, 
                            fill=grid_color, width=1, tags='grid')
        
        self.create_line(center_x, 0, center_x, self.height, 
                        fill='#333366', width=2, tags='grid')
        self.create_line(0, center_y, self.width, center_y, 
                        fill='#333366', width=2, tags='grid')
    
    def draw_coordinate_axes(self):
        center_x = self.width // 2
        center_y = self.height // 2
        
        self.create_line(0, center_y, self.width, center_y, 
                        fill='#333366', width=2, tags='axes')
        self.create_line(center_x, 0, center_x, self.height, 
                        fill='#333366', width=2, tags='axes')
        
        for x in range(-self.width//2, self.width//2 + 1, 100):
            canvas_x = x + center_x
            self.create_line(canvas_x, center_y - 5, canvas_x, center_y + 5, 
                            fill='#444477', width=1, tags='axes')
            if x != 0:
                self.create_text(canvas_x, center_y + 15, text=str(x),
                                fill='#8888aa', font=('Arial', 8), tags='axes')
        
        for y in range(-self.height//2, self.height//2 + 1, 100):
            canvas_y = y + center_y
            self.create_line(center_x - 5, canvas_y, center_x + 5, canvas_y,
                            fill='#444477', width=1, tags='axes')
            if y != 0:
                self.create_text(center_x - 15, canvas_y, text=str(-y),
                                fill='#8888aa', font=('Arial', 8), tags='axes')
        
        self.create_text(self.width - 20, center_y - 20, text="X",
                        fill='#8888aa', font=('Arial', 10, 'bold'), tags='axes')
        self.create_text(center_x + 20, 20, text="Y",
                        fill='#8888aa', font=('Arial', 10, 'bold'), tags='axes')
        self.create_text(center_x + 10, center_y + 10, text="(0,0)",
                        fill='#8888aa', font=('Arial', 8), tags='axes')
    
    def draw_fixed_stars(self, count: int = 25):
        for star_id in self.fixed_stars:
            self.delete(star_id)
        self.fixed_stars = []
        
        self.current_fixed_stars_count = count
        
        for _ in range(count):
            x = random.uniform(-self.width/2 + 10, self.width/2 - 10)
            y = random.uniform(-self.height/2 + 10, self.height/2 - 10)
            
            brightness = random.uniform(0.3, 1.0)
            size = random.uniform(1, 2.5)
            
            gray_value = int(200 * brightness)
            color = f'#{gray_value:02x}{gray_value:02x}{gray_value:02x}'
            
            star_id = self.create_star(x, y, color, size, brightness)
            self.fixed_stars.append(star_id)
    
    def update_fixed_stars_count(self, count: int):
        self.draw_fixed_stars(count)
    
    def create_star(self, x: float, y: float, color: str, 
                   size: float = 2.0, brightness: float = 1.0) -> int:
        canvas_x = x + self.width/2
        canvas_y = self.height/2 - y
        
        if brightness < 1.0:
            color = self.adjust_color_brightness(color, brightness)
        
        return self.create_oval(
            canvas_x - size, canvas_y - size,
            canvas_x + size, canvas_y + size,
            fill=color, outline=color, tags='star'
        )
    
    def adjust_color_brightness(self, color: str, brightness: float) -> str:
        if color.startswith('#'):
            r = int(color[1:3], 16)
            g = int(color[3:5], 16)
            b = int(color[5:7], 16)
            
            r = int(r * brightness)
            g = int(g * brightness)
            b = int(b * brightness)
            
            r = max(0, min(255, r))
            g = max(0, min(255, g))
            b = max(0, min(255, b))
            
            return f'#{r:02x}{g:02x}{b:02x}'
        return color
    
    def set_simulation_engine(self, engine: ParallaxEngine):
        self.simulation_engine = engine
        self.show_labels = engine.show_labels
        self.show_trail = engine.trail_enabled
    
    def start_animation(self):
        if self.simulation_engine and self.simulation_engine.is_running:
            self.animation_running = True
            self.animate()
    
    def stop_animation(self):
        self.animation_running = False
        if self.animation_id:
            self.after_cancel(self.animation_id)
            self.animation_id = None
    
    def animate(self):
        if not self.animation_running or not self.simulation_engine:
            return
    
        self.update_target_star()
        self.update_trail()
        
        speed = self.simulation_engine.animation_speed
        self.animation_id = self.after(speed, self.animate)
    
    def update_target_star(self):
        if not self.simulation_engine or not self.simulation_engine.target_star:
            return
        
        star = self.simulation_engine.target_star
        x, y = star.get_apparent_position()
        
        canvas_x = x + self.width/2
        canvas_y = self.height/2 - y
        
        if self.target_star_id is None:
            self.target_star_id = self.create_star(
                x, y, star.spectral_class.color, size=5
            )
            
            magnitude = star.get_apparent_magnitude()
            self.target_text_id = self.create_text(
                canvas_x, canvas_y - 20,
                text=f"{magnitude:.2f}",
                fill=star.spectral_class.color,
                font=('Arial', 10, 'bold'),
                tags='target_label'
            )
        else:
            self.coords(self.target_star_id,
                       canvas_x - 5, canvas_y - 5,
                       canvas_x + 5, canvas_y + 5)
            
            if self.target_text_id:
                magnitude = star.get_apparent_magnitude()
                self.coords(self.target_text_id, canvas_x, canvas_y - 20)
                self.itemconfig(self.target_text_id, 
                              text=f"{magnitude:.2f}")
                
                state = 'normal' if self.show_labels else 'hidden'
                self.itemconfig(self.target_text_id, state=state)
        
        if self.show_trail:
            self.trail_positions.append((canvas_x, canvas_y))
            if len(self.trail_positions) > self.max_trail_length:
                self.trail_positions.pop(0)
    
    def update_trail(self):
        if not self.show_trail:
            for elem in self.trail_elements:
                self.delete(elem)
            self.trail_elements.clear()
            self.trail_positions.clear()
            return
        
        for elem in self.trail_elements:
            self.delete(elem)
        self.trail_elements.clear()
        
        trail_color = '#ffff00'
        trail_radius = 1
        
        for x, y in self.trail_positions:
            trail_id = self.create_oval(
                x - trail_radius, y - trail_radius,
                x + trail_radius, y + trail_radius,
                fill=trail_color, outline=trail_color,
                tags='trail'
            )
            self.trail_elements.append(trail_id)
    
    def update_frame(self):
        if self.simulation_engine and self.simulation_engine.is_running:
            self.update_target_star()
            self.update_trail()
    
    def clear(self):
        self.stop_animation()
        
        if self.target_star_id:
            self.delete(self.target_star_id)
            self.target_star_id = None
        
        if self.target_text_id:
            self.delete(self.target_text_id)
            self.target_text_id = None
        
        for elem in self.trail_elements:
            self.delete(elem)
        self.trail_elements.clear()
        self.trail_positions.clear()
        
        self.delete('target_label')
        self.delete('trail')
    
    def resize(self, width: int, height: int):
        self.width = width
        self.height = height
        self.config(width=width, height=height)
        
        self.delete('grid')
        self.delete('axes')
        self.delete('star')  
        
        self.draw_reference_grid()
        self.draw_coordinate_axes()
        self.draw_fixed_stars(self.current_fixed_stars_count)