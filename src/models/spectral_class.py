import random
import math
from typing import List, Dict, Any, Optional


class SpectralClass:
    def __init__(self, class_letter: str, temperature: int, 
                 color: str, luminosity: float):
        self.class_letter = class_letter
        self.temperature = temperature
        self.color = color
        self.luminosity = luminosity
        
    def get_absolute_magnitude(self) -> float:
        return 4.83 - 2.5 * math.log10(self.luminosity)
    
    def get_info(self) -> Dict[str, Any]:
        return {
            'class': self.class_letter,
            'temperature': self.temperature,
            'color': self.color,
            'luminosity': self.luminosity,
            'absolute_magnitude': self.get_absolute_magnitude()
        }
    
    def __str__(self) -> str:
        return (f"Class {self.class_letter}: "
                f"T={self.temperature}K, L={self.luminosity} L☉")


class SpectralClassFactory:
    _SPECTRAL_CLASSES = [
        {
            'class': 'O',
            'temperature': 40000,
            'color': '#9bb0ff',
            'luminosity': 1000000
        },
        {
            'class': 'B',
            'temperature': 20000,
            'color': '#aabfff',
            'luminosity': 10000
        },
        {
            'class': 'A',
            'temperature': 8500,
            'color': '#cad7ff',
            'luminosity': 1000
        },
        {
            'class': 'F',
            'temperature': 6500,
            'color': '#f8f7ff',
            'luminosity': 100
        },
        {
            'class': 'G',
            'temperature': 5500,
            'color': '#fff4ea',
            'luminosity': 10
        },
        {
            'class': 'K',
            'temperature': 4000,
            'color': '#ffd2a1',
            'luminosity': 1
        },
        {
            'class': 'M',
            'temperature': 3000,
            'color': '#ffcc6f',
            'luminosity': 0.1
        }
    ]
    
    _instances: Dict[str, SpectralClass] = {}
    
    @classmethod
    def get_class(cls, class_letter: str) -> Optional[SpectralClass]:
        class_letter = class_letter.upper()
        
        if class_letter not in cls._instances:
            for data in cls._SPECTRAL_CLASSES:
                if data['class'] == class_letter:
                    cls._instances[class_letter] = SpectralClass(
                        class_letter=data['class'],
                        temperature=data['temperature'],
                        color=data['color'],
                        luminosity=data['luminosity']
                    )
                    break
        
        return cls._instances.get(class_letter)
    
    @classmethod
    def get_all_classes(cls) -> List[SpectralClass]:
        classes = []
        for data in cls._SPECTRAL_CLASSES:
            class_obj = cls.get_class(data['class'])
            if class_obj:
                classes.append(class_obj)
        return classes
    
    @classmethod
    def get_random(cls) -> SpectralClass:
        data = random.choice(cls._SPECTRAL_CLASSES)
        return cls.get_class(data['class'])
    
    @classmethod
    def get_by_temperature(cls, temperature: int) -> Optional[SpectralClass]:
        closest = None
        min_diff = float('inf')
        
        for data in cls._SPECTRAL_CLASSES:
            diff = abs(data['temperature'] - temperature)
            if diff < min_diff:
                min_diff = diff
                closest = cls.get_class(data['class'])
        
        return closest