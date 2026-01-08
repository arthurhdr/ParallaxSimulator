# Stellar Parallax simulator

This app is meant to be used on educational purposes to simulate how the stellar parallax is observed on real life telescopes, based on star properties and the telescope specifications

## Table of contents

- [Stellar parallax](#stellar-parallax)
- [Using the app](#using-the-app)
- [Demonstration](#demonstration)
- [Contributing](#contributing)

## Stellar parallax

Stellar parallax is the apparent shift of position (parallax) of any nearby star (or other object) against the background of distant stars. By extension, it is a method for determining the distance to the star through trigonometry, the stellar parallax method. As an example: Put your finger in front of your face and close your eye, then close this eye and open the other one, the finger position postion raltive to the background objects changed. Now change the finger distance from your face, make it closer or farther, did you see? The relative shift changed! We use something like that to measure our distance to stars, but instead of fingers we use our orbit or telescope orbits and using distant stars as background.

The parallax must not be confused with the star proper motion, one of the parameters of our simulation, which is the rate which the star moves relative to us due to its own velocity around the galaxy.

More information on how we measure star distance on real life using parallax can be found on this Gaia telescope [article](https://www.aanda.org/articles/aa/pdf/2018/08/aa32964-18.pdf)

## Using the app

To use the app you must clone this repo. On your favorite folder type

```bash
git clone https://github.com/arthurhdr/ParallaxSimulator
```

then change to the project folder

```bash
cd ParallaxSimulator
```

(Optional) Create a virtual enviroment

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

Install the required libraries

```bash
pip install -r requirements.txt
```

And then, finally run the app

```bash
python run.py
```

## Demonstration

![Demo gif](example.gif)

## Contributing

Contributions are welcome!

- Fork the Repository

- Create a Feature Branch: git checkout -b feature/amazing-feature

- Commit Your Changes: git commit -m 'Add amazing feature'

- Push to the Branch: git push origin feature/amazing-feature

- Open a Pull Request