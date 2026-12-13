# Prime Sieves
Prime Sieving is the process of of taking a set of integers and removing composite numbers until you are left with a set of prime numbers.  
I have implemented a few of these algorithms in python as well as animated some of them using Manim, a python based math animation software.

### Eratosthenes
Simplest Prime Sieving technique that starts with a set of integers and removes factors of known primes.

https://github.com/user-attachments/assets/b68fed1c-f82c-4475-b765-dbb783dd91bd

[My Code Implementation](https://github.com/Gabriel-Noah/Prime-Sieves/blob/main/erathosthenes.py)  
[My Animation Code](https://github.com/Gabriel-Noah/Prime-Sieves/blob/main/erathosthenes_animation.py)

### Atkin
Faster Algorithm that uses weird math.

https://github.com/user-attachments/assets/a72ea995-df0d-4c6f-976c-5ff0ab4abdac

[My Code Implementation](https://github.com/Gabriel-Noah/Prime-Sieves/blob/main/atkin.py)  
[My Animation Code](https://github.com/Gabriel-Noah/Prime-Sieves/blob/main/atkin_animation.py)

### Pritchard
Theoretically the fastest prime sieving algorithm creates progressively larger wheels to reduce the number of composites that need to be filtered out.

[Animation By Paul Pritchard](https://www.youtube.com/watch?v=F5l_DCGBIrg)  
[My Code Implementation](https://github.com/Gabriel-Noah/Prime-Sieves/blob/main/pritchard.py)

## Running Instructions
The easiest way to run the animation code is to use an online manim rendering website like [manim.varunrao.com](https://manim.varunrao.com) (Note: The videos will take a few minutes to generate).  
Otherwise if you wanted to render the videos locally you can install [manim](https://docs.manim.community/en/stable/installation.html) and some form of latex compiler. Then in the terminal you can run
```sh
git clone https://github.com/Gabriel-Noah/Prime-Sieves
cd Prime-Sieves
manim erathosthenes_animation.py Erathosthenes
manim atkin_animation.py Atkin
```
Then the video files will appear in the new directories media/videos/erathosthenes_animation/1080p60/Erathosthenes.mp4 and media/videos/atkin_animation/1080p60/Atkin.mp4 (Note: This will still take a minute).

## Sources
Sources I used making this project:

- [Wikipedia: Generation of Primes](https://en.wikipedia.org/wiki/Generation_of_primes)
- [Wikipedia: Sieve of Eratosthenes](https://en.wikipedia.org/wiki/Sieve_of_Eratosthenes)
- [Wikipedia: Sieve of Atkin](https://en.wikipedia.org/wiki/Sieve_of_Atkin)
- [Wikipedia: Sieve of Pritchard](https://en.wikipedia.org/wiki/Sieve_of_Pritchard)
- [YouTube: Generating the prime numbers by building successive wheels by Paul Pritchard](https://www.youtube.com/watch?v=F5l_DCGBIrg)
- [YouTube: Four wheels rolling by Paul Pritchard](https://www.youtube.com/watch?v=w8SuuZ_N8XE)

## AI Disclosure
Generative AI was used in this project for:

- Creating a shell script to auto compile and play manim videos on save
- Minor debugging of issues with manim
