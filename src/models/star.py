from typing import Optional
from .spectral_class import SpectralClass


class Star:
    def __init__(self, distance: float, base_x: float, base_y: float,
                 proper_motion_x: float, proper_motion_y: float,
                 spectral_class: SpectralClass, apparent_magnitude: float,
                 is_target: bool = False):
        self.distance = distance
        self.base_x = base_x
        self.base_y = base_y
        self.proper_motion_x = proper_motion_x
        self.proper_motion_y = proper_motion_y
        self.spectral_class = spectral_class
        self.apparent_magnitude = apparent_magnitude
        self.is_target = is_target
        
        self.apparent_x = base_x
        self.apparent_y = base_y
        
        self.graphic_id: Optional[int] = None
        self.text_id: Optional[int] = None
        
    def update_position(self, delta_x: float, delta_y: float) -> None:
        self.apparent_x = self.base_x + delta_x
        self.apparent_y = self.base_y + delta_y
        
    def get_apparent_position(self) -> tuple:
        return (self.apparent_x, self.apparent_y)
    
    def get_apparent_magnitude(self) -> float:
        return self.apparent_magnitude
    
    def get_color(self) -> str:
        return self.spectral_class.color
    
    def get_info(self) -> dict:
        return {
            'distance': self.distance,
            'apparent_magnitude': self.apparent_magnitude,
            'spectral_class': self.spectral_class.class_letter,
            'temperature': self.spectral_class.temperature,
            'luminosity': self.spectral_class.luminosity,
            'is_target': self.is_target,
            'position': self.get_apparent_position()
        }
    
    def __str__(self) -> str:
        target_str = " (Alvo)" if self.is_target else ""
        return (f"Star{target_str}: Class {self.spectral_class.class_letter}, "
                f"Distance: {self.distance:.2f} pc, "
                f"Magnitude: {self.apparent_magnitude:.2f}")