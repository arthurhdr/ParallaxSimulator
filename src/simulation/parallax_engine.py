import math
from typing import Dict, Any, Optional, List
from models.star import Star
from models.spectral_class import SpectralClassFactory
from .physics_calculator import PhysicsCalculator
from .star_generator import StarGenerator


class ParallaxEngine:
    def __init__(self):
        self.is_running = False
        self.time = 0.0
        
        self.distance = 1.0  
        self.vx = 0.0  
        self.vy = 0.0  
        self.resolution = 0.1  
        self.inclination = 0.0  
        self.time_step = 0.1  
        self.animation_speed = 50  
        self.num_background_stars = 100
        
        self.trail_enabled = False
        self.show_labels = False
        
        self.scaling_factor = 1.0
        self.cos_inclination = 1.0
        self.earth_radius = 1.0  
        
        self.target_star: Optional[Star] = None
        self.background_stars: List[Star] = []
        
        self.star_generator = StarGenerator()
        self.spectral_factory = SpectralClassFactory()
        
        self.trail_positions: List[tuple] = []
        self.max_trail_length = 500
        
    def configure(self, parameters: Dict[str, Any]) -> None:
        self.distance = parameters.get('distance', self.distance)
        self.vx = parameters.get('vx', self.vx)
        self.vy = parameters.get('vy', self.vy)
        self.resolution = parameters.get('resolution', self.resolution)
        self.inclination = parameters.get('inclination', self.inclination)
        self.time_step = parameters.get('time_step', self.time_step)
        self.animation_speed = parameters.get('animation_speed', self.animation_speed)
        self.num_background_stars = parameters.get('num_stars', self.num_background_stars)
        
        self.trail_enabled = parameters.get('trail_enabled', self.trail_enabled)
        self.show_labels = parameters.get('show_labels', self.show_labels)
        
        self.scaling_factor = PhysicsCalculator.calculate_scaling_factor(self.resolution)
        self.cos_inclination = math.cos(math.radians(self.inclination))
        
        self._validate_parameters()
        
        self._generate_stars()
        
    def _validate_parameters(self) -> None:
        if self.distance <= 0:
            raise ValueError("Distance must be positive.")
        if self.resolution <= 0:
            raise ValueError("Resolution must be positive.")
        if self.time_step <= 0:
            raise ValueError("Time step must be positive.")
        
    def _generate_stars(self) -> None:
        self.target_star = self.star_generator.generate_target_star(
            distance=self.distance,
            scaling_factor=self.scaling_factor,
            vx=self.vx,
            vy=self.vy
        )

        self.background_stars = []

        self.time = 0.0
        self.trail_positions = []
        
    def start(self) -> None:
        if not self.is_running:
            self.is_running = True
            
    def stop(self) -> None:
        self.is_running = False
        
    def pause(self) -> None:
        self.is_running = False
        
    def resume(self) -> None:
        if self.target_star is not None:
            self.is_running = True
            
    def clear(self) -> None:
        self.stop()
        self.time = 0.0
        self.target_star = None
        self.background_stars = []
        self.trail_positions = []
        
    def update(self) -> None:
        if not self.is_running:
            return
            
        self.time += self.time_step
        
        earth_x, earth_y = PhysicsCalculator.calculate_earth_position(self.time)
        
        if self.target_star:
            parallax_x, parallax_y = PhysicsCalculator.calculate_parallax_offset(
                earth_x, earth_y, self.target_star.distance,
                self.scaling_factor, self.cos_inclination
            )
            
            proper_x, proper_y = PhysicsCalculator.calculate_proper_motion_offset(
                self.target_star.proper_motion_x,
                self.target_star.proper_motion_y,
                self.time
            )
            
            self.target_star.update_position(
                parallax_x + proper_x,
                parallax_y + proper_y
            )
            
            if self.trail_enabled:
                self._update_trail(
                    self.target_star.apparent_x,
                    self.target_star.apparent_y
                )

    def get_current_time(self) -> float:
        return self.time
            
    def _update_trail(self, x: float, y: float) -> None:
        self.trail_positions.append((x, y))
        
        if len(self.trail_positions) > self.max_trail_length:
            self.trail_positions.pop(0)
            
    def get_trail_positions(self) -> List[tuple]:
        return self.trail_positions.copy()
    
    def get_au_per_pixel(self) -> float:
        return PhysicsCalculator.calculate_au_per_pixel(
            self.resolution, self.distance
        )
    
    def get_simulation_state(self) -> Dict[str, Any]:
        return {
            'time': self.time,
            'is_running': self.is_running,
            'distance': self.distance,
            'resolution': self.resolution,
            'au_per_pixel': self.get_au_per_pixel(),
            'num_background_stars': len(self.background_stars),
            'trail_enabled': self.trail_enabled,
            'show_labels': self.show_labels
        }