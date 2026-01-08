import random
from typing import List, Optional
from models.star import Star
from models.spectral_class import SpectralClass, SpectralClassFactory
from .physics_calculator import PhysicsCalculator


class StarGenerator:
    def __init__(self):
        self.spectral_factory = SpectralClassFactory()
    
    #def generate_background_stars(self, num_stars: int, scaling_factor: float,
    #                             max_distance: float = 50.0,
    #                             max_proper_speed: float = 50.0) -> List[Star]:
    #    stars = []
    #    
    #    for _ in range(num_stars):
    #        spectral_class = self.spectral_factory.get_random()
    #        
    #        distance = random.uniform(1.0, max_distance)
    #        
    #        true_vx = random.uniform(-max_proper_speed, max_proper_speed)
    #        true_vy = random.uniform(-max_proper_speed, max_proper_speed)
    #        
    #        apparent_vx = PhysicsCalculator.convert_proper_speed(
    #            true_vx, distance, scaling_factor
    #        )
    #        apparent_vy = PhysicsCalculator.convert_proper_speed(
    #            true_vy, distance, scaling_factor
    #        )
    #        
    #        initial_earth_x, initial_earth_y = PhysicsCalculator.calculate_earth_position(0)
    #        initial_parallax_x, initial_parallax_y = PhysicsCalculator.calculate_parallax_offset(
    #            initial_earth_x, initial_earth_y, distance, scaling_factor
    #        )
    #        
    #        random_x = random.uniform(-700, 700)
    #        random_y = random.uniform(-250, 250)
    #        
    #        base_x = random_x - initial_parallax_x
    #        base_y = random_y - initial_parallax_y
    #        
    #        magnitude = PhysicsCalculator.calculate_apparent_magnitude(
    #            distance, spectral_class.luminosity
    #        )
    #        
    #        star = Star(
    #            distance=distance,
    #            base_x=base_x,
    #            base_y=base_y,
    #            proper_motion_x=apparent_vx,
    #            proper_motion_y=apparent_vy,
    #            spectral_class=spectral_class,
    #            apparent_magnitude=magnitude,
    #            is_target=False
    #        )
    #        
    #        stars.append(star)
    #    
    #    return stars
    
    def generate_target_star(self, distance: float, scaling_factor: float,
                            vx: float = 0.0, vy: float = 0.0,
                            spectral_class: Optional[SpectralClass] = None) -> Star:
        if spectral_class is None:
            spectral_class = self.spectral_factory.get_random()
        
        magnitude = PhysicsCalculator.calculate_apparent_magnitude(
            distance, spectral_class.luminosity
        )
        
        star = Star(
            distance=distance,
            base_x=0.0,
            base_y=0.0,
            proper_motion_x=vx,
            proper_motion_y=vy,
            spectral_class=spectral_class,
            apparent_magnitude=magnitude,
            is_target=True
        )
        
        return star
    
    def generate_fixed_stars(self, num_stars: int, 
                            canvas_width: int, canvas_height: int) -> List[tuple]:
        stars = []
        for _ in range(num_stars):
            x = random.uniform(0, canvas_width)
            y = random.uniform(0, canvas_height)
            brightness = random.uniform(0.5, 1.0)
            size = random.uniform(1, 2)
            stars.append((x, y, brightness, size))
        return stars