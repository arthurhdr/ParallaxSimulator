import math
from typing import Tuple


class PhysicsCalculator:
    @staticmethod
    def calculate_earth_position(time: float) -> Tuple[float, float]:
        theta = 2 * math.pi * time
        earth_x = math.cos(theta)
        earth_y = math.sin(theta)
        return earth_x, earth_y
    
    @staticmethod
    def calculate_parallax_offset(earth_x: float, earth_y: float, 
                                 distance: float, scaling_factor: float,
                                 cos_inclination: float = 1.0) -> Tuple[float, float]:
        parallax_x = -earth_x / distance * scaling_factor
        parallax_y = -earth_y / distance * scaling_factor * cos_inclination
        return parallax_x, parallax_y
    
    @staticmethod
    def calculate_proper_motion_offset(vx: float, vy: float, 
                                      time: float) -> Tuple[float, float]:
        proper_x = vx * time
        proper_y = vy * time
        return proper_x, proper_y
    
    @staticmethod
    def calculate_apparent_magnitude(distance: float, 
                                    luminosity: float) -> float:
        absolute_magnitude = 4.83 - 2.5 * math.log10(luminosity)
        apparent_magnitude = absolute_magnitude - 5 + 5 * math.log10(distance)
        return apparent_magnitude
    
    @staticmethod
    def calculate_scaling_factor(resolution: float) -> float:
        return 1.0 / resolution if resolution != 0 else 0
    
    @staticmethod
    def calculate_au_per_pixel(resolution: float, distance: float) -> float:
        return resolution * distance
    
    @staticmethod
    def convert_proper_speed(true_speed: float, distance: float,
                           scaling_factor: float) -> float:
        return true_speed * scaling_factor / distance